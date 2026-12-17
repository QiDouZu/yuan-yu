#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate sha256sum.txt for the published tree (raw bytes, all files except itself).
Excludes .git, __pycache__, *.pyc, and sha256sum.txt itself.
"""
import hashlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "__pycache__", ".lake", "workbench"}  # workbench 不属于发布树（2026-12-18 清理误推）
SKIP_SUFFIX = (".pyc", ".pyo")
lines = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
    for fn in sorted(filenames):
        if fn.endswith(SKIP_SUFFIX):
            continue
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        if rel == "sha256sum.txt":
            continue
        h = hashlib.sha256(open(full, "rb").read()).hexdigest()
        lines.append((rel, h))
lines.sort(key=lambda x: x[0])
with open(os.path.join(ROOT, "sha256sum.txt"), "w", encoding="utf-8", newline="\n") as f:
    for rel, h in lines:
        f.write(h + "  " + rel + "\n")
print("manifest entries:", len(lines))
