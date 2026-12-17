#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_references.py — 校验 REFERENCES/1（层 R）

检查：
  1. refs 数 = contracts 的 evidence 字符串总数；每条 ref_id = <contract>#<idx> 一一对应；
  2. kinds 非空且都在词表内；primary 在 kinds 里；
  3. atoms：file 存在、name 在文件里按声明正则命中的行号=atom.line；decl_kind 合法；
  4. conditions_from_contract 带 assumptions/scope_regime/scope_domain；
  5. 汇总：未解析 token 数、proven 契约里的原子数；未解析 token 列入 WARN（缩写/伪名）。
"""
import json, os, re, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
VOCAB = ['lean_local','lean_module','mathlib','authority','external_conjecture','internal_hypothesis','audit_record','internal_derivation']

def main():
    fails = []
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    rf = json.load(open(os.path.join(HERE, 'references.json'), encoding='utf-8'))
    refs = rf['refs']; atoms = rf['lean_atoms']
    # 1
    expected = []
    for c in data['contracts']:
        for i, txt in enumerate(c.get('evidence') or []):
            expected.append(('%s#%d' % (c['id'], i), txt))
    if len(refs) != len(expected): fails.append('refs 数 %d != evidence 数 %d' % (len(refs), len(expected)))
    byid = {r['ref_id']: r for r in refs}
    for rid, txt in expected:
        r = byid.get(rid)
        if not r: fails.append('缺 ref ' + rid); continue
        if r['text'] != txt: fails.append('ref 文本不一致 ' + rid)
    # 2
    for r in refs:
        if not r.get('kinds'): fails.append(r['ref_id'] + ' kinds 空')
        for k in r.get('kinds', []):
            if k not in VOCAB: fails.append(r['ref_id'] + ' kind 词表外 ' + k)
        if r.get('primary') not in (r.get('kinds') or []): fails.append(r['ref_id'] + ' primary 不在 kinds')
        cc = r.get('conditions_from_contract') or {}
        for k in ('assumptions', 'scope_regime', 'scope_domain'):
            if k not in cc or cc[k] in ('', None): fails.append(r['ref_id'] + ' conditions 缺 ' + k)
    # 3
    cache = {}
    for a in atoms:
        fp = None
        for sub in ('bridge_20261218', 'lean_audit', 'transparent_student'):
            p = os.path.join(ROOT, sub, a['file'])
            if os.path.isfile(p): fp = p; break
        if not fp: fails.append('atom 文件不存在 %s (%s)' % (a['file'], a['name'])); continue
        if fp not in cache: cache[fp] = open(fp, encoding='utf-8').read().splitlines()
        lines = cache[fp]
        ln = a.get('line', 0)
        if not (1 <= ln <= len(lines)): fails.append('atom 行号越界 %s %s:%s' % (a['name'], a['file'], ln)); continue
        m = re.match(r"^\s*(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|structure|abbrev|inductive|class|instance)\s+([A-Za-z_][A-Za-z0-9_'.]*)", lines[ln-1])
        if not m or m.group(2) != a['name']:
            fails.append('atom 行号/名字不匹配 %s %s:%s' % (a['name'], a['file'], ln))
        if m and m.group(1) != a['decl_kind']: fails.append('atom decl_kind 不符 %s: %s vs %s' % (a['name'], a['decl_kind'], m.group(1)))
    # 4 totals 一致性
    t = rf['totals']
    if t['evidence_strings'] != len(refs): fails.append('totals.evidence_strings 不一致')
    if t['atoms_resolved'] != len(atoms): fails.append('totals.atoms_resolved 不一致')
    # 5 unresolved
    unres = []
    for r in refs:
        for tok in r.get('unresolved_tokens', []): unres.append(r['ref_id'] + ':' + tok)
    print('refs=%d atoms=%d unresolved_tokens=%d' % (len(refs), len(atoms), len(unres)))
    print('primary:', dict(Counter(r['primary'] for r in refs)))
    print('atoms_by_decl:', dict(Counter(a['decl_kind'] for a in atoms)))
    if unres: print('WARN unresolved tokens (缩写/伪名，原样保留):', ', '.join(unres))
    print('FAILS:', len(fails))
    for f in fails[:30]: print('  ', f)
    print('REFERENCES VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
