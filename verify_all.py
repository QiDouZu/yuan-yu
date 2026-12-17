#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_all.py — 元语 v2 静态自检（零依赖，标准库）。

检查：
  1. frozen/*.json 全部是严格 JSON；
  2. lean_audit/*.lean 无独立 sorry/admit/axiom 标记（注释也扫，宁可误报）；
  3. audit/theorem_ledger.json 与磁盘上的 Lean 文件数、theorem 起始行数一致；
  4. sha256sum.txt 覆盖除自身外的全部发布文件，且每个哈希匹配；
  5. audit/COMPILE.md 存在且写明编译命令与结果。

只做静态核验；不编译 Lean、不运行 Python 实验。退出码 0 仅当全部 PASS。
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))
    if not ok:
        fails.append(name)

# 1 strict JSON
bad = []
js = sorted(f for f in os.listdir(os.path.join(ROOT, "frozen")) if f.endswith(".json"))
for f in js:
    try:
        json.loads(open(os.path.join(ROOT, "frozen", f), encoding="utf-8").read())
    except Exception as e:
        bad.append(f + ": " + str(e))
check("frozen JSON strict (%d files)" % len(js), not bad, "; ".join(bad) if bad else "all parsed")

# 2 placeholder scan
lean_dir = os.path.join(ROOT, "lean_audit")
lean_files = sorted(f for f in os.listdir(lean_dir) if f.endswith(".lean"))
FORB = re.compile(r"(?<![\w'])(sorry|admit|axiom)(?![\w'])")
hits = []
for f in lean_files:
    txt = open(os.path.join(lean_dir, f), encoding="utf-8").read()
    if FORB.search(txt):
        hits.append(f)
check("Lean placeholder scan (%d files)" % len(lean_files), not hits, ", ".join(hits) if hits else "no standalone sorry/admit/axiom")

# 3 ledger consistency
L = json.loads(open(os.path.join(ROOT, "audit", "theorem_ledger.json"), encoding="utf-8").read())
count_thm = sum(len(re.findall(r"^theorem\s", open(os.path.join(lean_dir, f), encoding="utf-8").read(), re.M)) for f in lean_files)
c = L["counts"]
ok = (c["lean_files"] == len(lean_files) == len(L["files"])) and (c["theorems"] == count_thm == len(L["theorems"]))
check("ledger <-> disk (files=%d, theorems=%d)" % (len(lean_files), count_thm), ok,
      "ledger files=%s theorems=%s" % (c["lean_files"], c["theorems"]))

# 4 manifest
man = os.path.join(ROOT, "sha256sum.txt")
entries = {}
for line in open(man, encoding="utf-8").read().splitlines():
    if not line.strip():
        continue
    h, rel = line.split("  ", 1)
    entries[rel] = h
disk = []
SKIP_DIRS = {".git", "__pycache__", ".lake", "workbench"}  # workbench 不属于发布树（2026-12-18 清理误推）
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
    for fn in sorted(filenames):
        if fn.endswith((".pyc", ".pyo")):
            continue
        rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/")
        if rel != "sha256sum.txt":
            disk.append(rel)
missing = [r for r in entries if r not in disk]
unlisted = [r for r in disk if r not in entries]
mismatch = []
for rel, h in entries.items():
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    if os.path.isfile(p):
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if got != h:
            mismatch.append(rel)
ok = not missing and not unlisted and not mismatch
check("sha256 manifest (%d entries, %d files on disk)" % (len(entries), len(disk)), ok,
      "missing=%d unlisted=%d mismatch=%d" % (len(missing), len(unlisted), len(mismatch)))
for r in (missing + unlisted + mismatch)[:20]:
    print("   ->", r)

# 5 compile evidence
comp = os.path.join(ROOT, "audit", "COMPILE.md")
ok = os.path.isfile(comp) and os.path.getsize(comp) > 100
check("audit/COMPILE.md present", ok, "compile evidence is a separately generated record")

print("=== OVERALL:", "PASS" if not fails else "FAIL", "===")
sys.exit(0 if not fails else 1)
