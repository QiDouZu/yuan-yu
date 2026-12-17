#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_derivations.py — 校验 DERIVATIONS/1（推导记录）+ LEAN_FORMS/1（Lean 四段式形式）"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    fails = []
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    dr = json.load(open(os.path.join(HERE, 'derivation_records.json'), encoding='utf-8'))
    lf = json.load(open(os.path.join(HERE, 'lean_forms.json'), encoding='utf-8'))
    idx = json.load(open(os.path.join(HERE, 'lean_shape_index.json'), encoding='utf-8'))
    recs = {r['id']: r for r in dr.get('records', [])}
    ids = [c['id'] for c in data['contracts']]
    if set(recs) != set(ids): fails.append('derivation records 集合 != contracts')
    if dr.get('count') != len(recs): fails.append('derivations count')
    cards = {c['id']: c for c in crit['cards']}
    for cid, card in cards.items():
        r = recs.get(cid, {})
        ths = r.get('lean_forms') or []
        if not ths: fails.append(cid + ' proven 缺 lean_forms 参考')
        got = set(t['theorem'] for t in ths)
        want = set(card['L']['theorem_names'])
        if not want.issubset(got): fails.append(cid + ' lean_forms 未覆盖 criteria theorem_names: %s' % (want - got))
        for t in ths:
            for k in ('P', 'H', 'C'):
                if not t.get(k): fails.append('%s/%s 缺 %s' % (cid, t.get('theorem'), k))
            if not t.get('R'): fails.append('%s/%s 缺 R（tactics 形式化参考）' % (cid, t.get('theorem')))
    for cid in cards:
        if not os.path.isfile(os.path.join(HERE, 'derivations', cid + '.md')):
            fails.append(cid + ' 缺 derivations/<id>.md')
    if lf.get('schema') != 'LEAN_FORMS/1': fails.append('lean_forms schema')
    if lf.get('count') != len(lf.get('entries', [])): fails.append('lean_forms count')
    if lf.get('count') != idx.get('total'): fails.append('lean_forms count != shape index total (%s vs %s)' % (lf.get('count'), idx.get('total')))
    for e in lf.get('entries', []):
        if not e.get('name') or not e.get('C'): fails.append('lean_form 条目缺 name/C: %s' % e.get('name'))
        if not e.get('R') or 'tactics' not in e['R'] or 'proof_style' not in e['R']:
            fails.append('lean_form R 字段缺: %s' % e['name'])
    print('derivation_records=%d with_lean_forms=%d | lean_forms=%d (R filled %d)' % (len(recs), sum(1 for r in recs.values() if r.get('lean_forms')), lf.get('count', 0), sum(1 for e in lf.get('entries', []) if e.get('R'))))
    print('FAILS:', len(fails))
    for f in fails[:20]: print('  ', f)
    print('DERIVATIONS VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
