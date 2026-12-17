#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""stage_sync.py — 阶段性同步入口（2026-12-18 起取代“改一点推一点”）

只在里程碑达成时跑一次：
  1. audit/contract/build_all.py      重建 + 全校验
  2. audit/contract/stamp_version.py  可选：--version/--note 追加判据级版本锚
  3. tools/make_manifest.py           重生成 sha256sum.txt（排除 workbench 等）
  4. verify_all.py                    5/5 静态自检
  5. tools/push_github.py             默认 dry-run 预览；--apply 才推（不带 --delete）
任何一步非 0 立即停止，不推半成品。
用法：
  python tools/stage_sync.py --version v3.0.5-framework --note "..." --message "..." --apply
"""
import argparse, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable

def run(args, label):
    print('==== %s ====' % label, flush=True)
    p = subprocess.run(args)
    if p.returncode != 0:
        print('STOP at %s (exit %d)' % (label, p.returncode))
        sys.exit(p.returncode)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--version'); ap.add_argument('--note', default='')
    ap.add_argument('--message', default='')
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    run([PY, '-X', 'utf8', os.path.join(ROOT, 'audit', 'contract', 'build_all.py')], 'build_all')
    if a.version:
        run([PY, '-X', 'utf8', os.path.join(ROOT, 'audit', 'contract', 'stamp_version.py'), '--version', a.version, '--note', a.note], 'stamp_version')
    run([PY, '-X', 'utf8', os.path.join(ROOT, 'tools', 'make_manifest.py')], 'make_manifest')
    run([PY, '-X', 'utf8', os.path.join(ROOT, 'verify_all.py')], 'verify_all')
    push = [PY, '-X', 'utf8', os.path.join(ROOT, 'tools', 'push_github.py')]
    if a.apply: push.append('--apply')
    if a.message: push += ['--message', a.message]
    run(push, 'push_github' + (' --apply' if a.apply else ' (dry-run)'))
    print('STAGE_SYNC', 'DONE' if a.apply else 'PREVIEWED')

if __name__ == '__main__':
    main()
