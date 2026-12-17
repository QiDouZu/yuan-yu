#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_authority_forms.py — 校验 AUTHORITY_FORMS/1（权威的四段式参考）"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    fails = []
    ar = json.load(open(os.path.join(HERE, 'authority_registry.json'), encoding='utf-8'))
    af = json.load(open(os.path.join(HERE, 'authority_forms.json'), encoding='utf-8'))
    if af.get('schema') != 'AUTHORITY_FORMS/1': fails.append('schema')
    entries = af.get('entries', [])
    if len(entries) != ar.get('count'): fails.append('count != registry count')
    ids = [e['id'] for e in entries]
    if len(ids) != len(set(ids)): fails.append('id 重复')
    for e in entries:
        for k in ('P', 'H', 'R', 'C'):
            if k not in e: fails.append('%s 缺 %s' % (e.get('id'), k))
        if e['H'].get('H_status') == 'curated_from_coords' and not e['H'].get('assumptions'): fails.append(e['id'] + ' curated H 空')
        if not e['P'].get('claim_area'): fails.append(e['id'] + ' P.claim_area 空')
        if not e['R'].get('verification_level'): fails.append(e['id'] + ' R.verification_level 空')
    print('authority_forms=%d with_curated_H=%d' % (len(entries), sum(1 for x in entries if x['H'].get('H_status') == 'curated_from_coords')))
    print('FAILS:', len(fails))
    for f in fails[:20]: print('  ', f)
    print('AUTHORITY_FORMS VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
