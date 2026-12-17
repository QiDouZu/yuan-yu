#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""push_github.py — 元语仓库同步器（v3）

替代旧 _upload.ps1（逐文件 PUT contents，无 sha 必 422）。
做法：先比对本地文件与远端 tree 的 git blob SHA1，只把「新增/改动」的文件
用 GitHub Git Data API 一次提交：blob → tree(base_tree=head) → commit(单父) → ref。

用法：
  python tools/push_github.py                 # 只预览差异（dry-run，不发写请求）
  python tools/push_github.py --apply         # 真正提交
  python tools/push_github.py --apply --message "..." 
  python tools/push_github.py --delete        # 额外把远端多出的文件删掉（默认不删，只列出）
  python tools/push_github.py --repo QiDouZu/yuan-yu --branch main

依赖：gh CLI 已登录（repo 权限）。仅用标准库。
失败原则：任何一步 gh api 非 0 立即抛错退出，不重试、不猜测。
"""
import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import time
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKIP_DIRS = {".git", "__pycache__", ".lake", "workbench"}  # workbench: 另一会话的临时工作区，不属于元语仓库（2026-12-18 清理误推）
SKIP_SUFFIX = (".pyc", ".pyo")
DEFAULT_MSG = "元语 v3：同步本地与远端（本轮据 META 推导卷 §14 调整元数据/README 下一步/上传器）"


def gh_exe():
    exe = shutil.which("gh")
    if not exe:
        raise SystemExit("找不到 gh.exe（GitHub CLI）。请确认 PATH。")
    return exe


def gh(args, payload=None, binary=False):
    """调用 gh；payload 走 stdin（UTF-8 JSON）。返回 stdout 文本/字节。"""
    exe = gh_exe()
    data = None
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    last = None
    for attempt in range(3):
        p = subprocess.run([exe] + args, input=data, capture_output=True)
        if p.returncode == 0:
            return p.stdout if binary else p.stdout.decode("utf-8", "replace")
        err = p.stderr.decode("utf-8", "replace").strip()
        out = p.stdout.decode("utf-8", "replace").strip()
        last = (p.returncode, err or out)
        low = (err + " " + out).lower()
        if attempt < 2 and ("timeout" in low or "tls" in low or "connection" in low or "502" in low or "503" in low):
            time.sleep(2 + attempt * 2)
            continue
        break
    raise SystemExit("gh api 失败（exit %d）：%s\n%s" % (last[0], " ".join(args[:3]), last[1][:1500]))


def local_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            if fn.endswith(SKIP_SUFFIX):
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/")
            out.append(rel)
    return out


def blob_sha(path):
    b = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(b))
    h.update(b)
    return h.hexdigest()


def remote_state(repo, branch):
    info = json.loads(gh(["api", "repos/%s/git/ref/heads/%s" % (repo, branch)]))
    head = info["object"]["sha"]
    tree = json.loads(gh(["api", "repos/%s/git/trees/%s?recursive=1" % (repo, head)]))
    if tree.get("truncated"):
        raise SystemExit("远端 tree 被截断，本脚本不支持（仓库过大）。")
    blobs = {}
    for e in tree["tree"]:
        if e["type"] == "blob":
            blobs[e["path"]] = e["sha"]
    return head, blobs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="真正写入；缺省只预览")
    ap.add_argument("--delete", action="store_true", help="把远端多出的文件从提交里删掉（默认不删）")
    ap.add_argument("--repo", default="QiDouZu/yuan-yu")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--message", default=DEFAULT_MSG)
    a = ap.parse_args()

    head, remote = remote_state(a.repo, a.branch)
    local = local_files()
    localset = set(local)

    added, changed, same = [], [], 0
    for rel in local:
        if rel not in remote:
            added.append(rel)
        elif remote[rel] != blob_sha(os.path.join(ROOT, rel.replace("/", os.sep))):
            changed.append(rel)
        else:
            same += 1
    remote_only = sorted(k for k in remote if k not in localset)
    deleted = remote_only if a.delete else []

    print("repo=%s branch=%s head=%s" % (a.repo, a.branch, head[:10]))
    print("local=%d remote=%d same=%d added=%d changed=%d remote_only=%d delete=%d" % (
        len(local), len(remote), same, len(added), len(changed), len(remote_only), len(deleted)))
    for rel in added:
        print("  + " + rel)
    for rel in changed:
        print("  M " + rel)
    for rel in remote_only:
        print(("  - " if a.delete else "  ! remote-only（不删）") + rel)

    if not (added or changed or deleted):
        print("无差异，无需提交。")
        return 0
    if not a.apply:
        print("dry-run：未写入。加 --apply 才提交。")
        return 0

    # 1) tree 条目直接内联内容（省掉逐文件 POST blobs；网络差时少几十次往返）
    entries = []
    for rel in added + changed:
        raw = open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb").read()
        try:
            content = raw.decode("utf-8")
            entries.append({"path": rel, "mode": "100644", "type": "blob", "content": content})
        except UnicodeDecodeError:
            content = base64.b64encode(raw).decode("ascii")
            sha = json.loads(gh(["api", "--method", "POST", "repos/%s/git/blobs" % a.repo, "--input", "-"],
                                {"content": content, "encoding": "base64"}))["sha"]
            entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": sha})
    for rel in deleted:
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": None})

    # 2) tree（base_tree=head：未列出的文件保持不变）
    tree = json.loads(gh(["api", "--method", "POST", "repos/%s/git/trees" % a.repo, "--input", "-"],
                         {"base_tree": head, "tree": entries}))["sha"]

    # 3) commit（单父 = 当前 head）
    commit = json.loads(gh(["api", "--method", "POST", "repos/%s/git/commits" % a.repo, "--input", "-"],
                           {"message": a.message, "tree": tree, "parents": [head]}))["sha"]

    # 4) 快进 ref（非强制：若期间远端被推进则失败，交给人重新跑）
    gh(["api", "--method", "PATCH", "repos/%s/git/refs/heads/%s" % (a.repo, a.branch), "--input", "-"],
       {"sha": commit, "force": False})
    print("PUSHED commit=%s tree=%s" % (commit, tree))
    return 0


if __name__ == "__main__":
    sys.exit(main())
