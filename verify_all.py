#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""yuan-yu publish layer -- one-click, zero-dependency STATIC verification.

Usage (from the repository root, Python 3 standard library only):
    python verify_all.py
    python verify_all.py --verbose    # also print every manifest row

What it really checks:
  1. frozen/ (11 files)       all 9 *.json parse as strict JSON, prints top-level schema / dated;
                              the 2 *.py (fivestate.py, schema_unify.py) are byte-checked in check 4
  2. lean_audit/*.lean        no standalone `sorry`, `admit` or `axiom` token
  3. twin-brain key .py       exists and its raw bytes match sha256sum.txt
  4. sha256sum.txt            every recorded file matches its sha256

Boundaries (read this before treating PASS as more than it is):
  * STATIC ONLY. This script does not compile Lean and does not import, compile or run any twin-brain Python.
  * The Fraction self-consistency run of the twin-brain scripts is NOT reproduced here; those scripts depend on local modules/paths outside this publish copy.
  * Lean compilation needs Lean 4.36.0 + Mathlib installed locally, see verify.md.
  * Exit code 0 = every check below passed; 1 = at least one FAIL.
"""
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
MANIFEST_NAME = "sha256sum.txt"
VERBOSE = ("--verbose" in sys.argv[1:]) or ("-v" in sys.argv[1:])

# Release anchors for this publish snapshot.
EXPECTED_FROZEN_FILES = 11  # 9 .json + 2 .py (fivestate.py, schema_unify.py)
EXPECTED_FROZEN_JSON = 9
EXPECTED_LEAN_FILES = 29
EXPECTED_MANIFEST_ENTRIES = 60

# Five key Python anchors shipped in twin-brain/. Every one must exist and match sha256sum.txt.
KEY_PY = ("complete_logic.py", "couple_lift.py", "couple_lift_n.py", "mount_checker.py", "moment_lift.py")

FORBIDDEN_LEAN = ("sorry", "admit", "axiom")
# Standalone token only: do not flag ordinary identifiers such as Gate.admits.
FORBIDDEN_RE = re.compile(r"(?<![\w'])(sorry|admit|axiom)(?![\w'])")
MANIFEST_LINE_RE = re.compile(r"^([0-9a-f]{64})  (.+)$")


def sha256_file(path):
    """sha256 of raw on-disk bytes (no newline/BOM normalisation)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def reject_nonstandard_constant(token):
    raise ValueError("non-standard JSON constant: " + token)


def parse_manifest(root):
    """Return (entries, problems). entries maps relative POSIX path -> expected sha256."""
    path = root / MANIFEST_NAME
    entries = {}
    problems = []
    if not path.is_file():
        return entries, ["missing " + MANIFEST_NAME]
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return entries, ["cannot read %s: %s" % (MANIFEST_NAME, exc)]
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        m = MANIFEST_LINE_RE.match(line)
        if not m:
            problems.append("%s:%d malformed line" % (MANIFEST_NAME, lineno))
            continue
        digest, rel = m.group(1), m.group(2)
        pure = PurePosixPath(rel)
        if pure.is_absolute() or ".." in pure.parts or "\\" in rel or ":" in rel:
            problems.append("%s:%d unsafe path %r" % (MANIFEST_NAME, lineno, rel))
            continue
        if rel in entries:
            problems.append("%s:%d duplicate path %s" % (MANIFEST_NAME, lineno, rel))
            continue
        entries[rel] = digest
    return entries, problems


def check_frozen(root):
    print("[1/4] frozen/*.json  -- well-formed strict JSON, print schema / dated")
    frozen = root / "frozen"
    all_files = sorted(p for p in frozen.rglob("*") if p.is_file()) if frozen.is_dir() else []
    files = [p for p in all_files if p.suffix == ".json"]
    other_files = [p for p in all_files if p.suffix != ".json"]
    passed = 0
    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_nonstandard_constant)
            if not isinstance(data, dict):
                raise ValueError("top-level JSON value is %s, expected object" % type(data).__name__)
        except (OSError, UnicodeError, ValueError) as exc:
            print("  FAIL  %s  %s" % (path.name, exc))
            continue
        passed += 1
        schema = data.get("schema", "<absent>")
        dated = data.get("dated", "<absent>")
        print("  PASS  %-28s schema=%s  dated=%s" % (path.name, schema, dated))
    total = len(files)
    frozen_total = len(all_files)
    ok = (passed == total) and (total == EXPECTED_FROZEN_JSON) and (frozen_total == EXPECTED_FROZEN_FILES)
    print("  -> %s frozen JSON: %d/%d parsed; expected %d JSON" % ("PASS" if ok else "FAIL", passed, total, EXPECTED_FROZEN_JSON))
    print("     frozen/ total files: %d (expected %d = %d JSON + %d non-JSON: %s); non-JSON files are byte-checked in [4/4]" % (frozen_total, EXPECTED_FROZEN_FILES, total, len(other_files), ", ".join(p.name for p in other_files) or "none"))
    return ok, "frozen/ files (%d/%d total; JSON well-formed %d/%d)" % (frozen_total, EXPECTED_FROZEN_FILES, passed, total)


def check_lean(root):
    print("[2/4] lean_audit/*.lean  -- forbidden placeholder scan: sorry / admit / axiom")
    launch = root / "lean_audit"
    files = sorted(launch.glob("*.lean")) if launch.is_dir() else []
    clean = 0
    total_hits = 0
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            print("  FAIL  %s  unreadable: %s" % (path.name, exc))
            continue
        hits = []
        for m in FORBIDDEN_RE.finditer(text):
            lineno = text.count("\n", 0, m.start()) + 1
            hits.append("%s@line %d" % (m.group(1), lineno))
        if hits:
            total_hits += len(hits)
            print("  FAIL  %s  forbidden token(s): %s" % (path.name, ", ".join(hits)))
        else:
            clean += 1
            if VERBOSE:
                print("  PASS  %s" % path.name)
    total = len(files)
    ok = (clean == total) and (total == EXPECTED_LEAN_FILES) and total_hits == 0
    print("  -> %s lean placeholder scan: %d/%d clean, %d forbidden token(s); expected %d files" % ("PASS" if ok else "FAIL", clean, total, total_hits, EXPECTED_LEAN_FILES))
    print("     note: raw textual scan of standalone tokens (comments included; identifiers like `admits` do not match).")
    return ok, "Lean placeholder scan (%d/%d clean)" % (clean, total)


def check_key_py(root, manifest):
    print("[3/4] twin-brain key .py  -- exists + sha256 matches sha256sum.txt (NO execution)")
    present = verified = 0
    required_missing = 0
    for name in KEY_PY:
        rel = "twin-brain/" + name
        path = root / "twin-brain" / name
        if not path.is_file():
            required_missing += 1
            print("  FAIL  %s  required anchor is missing" % rel)
            continue
        present += 1
        try:
            actual = sha256_file(path)
        except OSError as exc:
            print("  FAIL  %s  unreadable: %s" % (rel, exc))
            continue
        expected = manifest.get(rel)
        if expected is None:
            print("  FAIL  %s  no manifest record; actual sha256=%s" % (rel, actual))
        elif actual == expected:
            verified += 1
            print("  PASS  %s  sha256=%s" % (rel, actual))
        else:
            print("  FAIL  %s  sha256 mismatch: actual=%s expected=%s" % (rel, actual, expected))
    expected_present = len(KEY_PY)
    ok = (present == expected_present) and (verified == expected_present) and required_missing == 0
    print("  -> %s key Python anchors: %d/%d shipped files sha256-matched" % ("PASS" if ok else "FAIL", verified, expected_present))
    return ok, "key Python anchors (%d/%d shipped and sha256-matched)" % (verified, expected_present)


def check_manifest(root, entries, problems):
    print("[4/4] sha256sum.txt  -- every recorded file matches its sha256 (raw bytes)")
    matched = 0
    total = len(entries)
    for rel, expected in entries.items():
        path = root / rel
        if not path.is_file():
            print("  FAIL  %s  missing file" % rel)
            continue
        try:
            actual = sha256_file(path)
        except OSError as exc:
            print("  FAIL  %s  unreadable: %s" % (rel, exc))
            continue
        if actual == expected:
            matched += 1
            if VERBOSE:
                print("  PASS  %s  %s" % (actual, rel))
        else:
            print("  FAIL  %s  sha256 mismatch: actual=%s expected=%s" % (rel, actual, expected))
    for problem in problems:
        print("  FAIL  %s" % problem)
    ok = (matched == total) and (total == EXPECTED_MANIFEST_ENTRIES) and not problems
    print("  -> %s sha256 manifest: %d/%d entries match; expected %d entries; malformed/problem lines=%d" % ("PASS" if ok else "FAIL", matched, total, EXPECTED_MANIFEST_ENTRIES, len(problems)))
    print("     note: sha256sum.txt cannot list its own hash and is intentionally not self-checked.")
    return ok, "sha256 manifest (%d/%d match)" % (matched, total)


def main():
    print("=== yuan-yu publish layer: zero-dependency static verification ===")
    print("repo root: %s" % ROOT)
    entries, problems = parse_manifest(ROOT)
    results = []
    ok, label = check_frozen(ROOT)
    results.append((ok, label))
    ok, label = check_lean(ROOT)
    results.append((ok, label))
    ok, label = check_key_py(ROOT, entries)
    results.append((ok, label))
    ok, label = check_manifest(ROOT, entries, problems)
    results.append((ok, label))
    all_ok = all(item[0] for item in results)
    print("=== PASS/FAIL SUMMARY ===")
    for ok, label in results:
        print("  %s  %s" % ("PASS" if ok else "FAIL", label))
    print("OVERALL: %s" % ("PASS" if all_ok else "FAIL"))
    print("Scope: STATIC ONLY -- no Lean compilation, no Python import/execution, no Fraction rerun.")
    print("Lean compilation needs Lean 4.36.0 + Mathlib installed locally; see verify.md.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
