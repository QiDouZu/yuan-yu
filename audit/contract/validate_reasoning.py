#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_reasoning.py — 校验 REASONING/1（L2 推理谱系）"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    fails = []
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    rs = json.load(open(os.path.join(HERE, 'reasoning.json'), encoding='utf-8'))
    chains = rs.get('chains', [])
    ints = [c['id'] for c in data['contracts'] if c['id'].startswith('INT-')]
    ids = [c['id'] for c in chains]
    if set(ids) != set(ints): fails.append('chains 集合 != INT-* 集合: %s vs %s' % (ids, ints))
    if len(ids) != len(set(ids)): fails.append('chain id 重复')
    cby = {c['id']: c for c in data['contracts']}
    for ch in chains:
        cid = ch['id']
        kinds = [s.get('kind') for s in ch.get('steps', [])]
        if kinds != ['references', 'shared_structure', 'layered_conclusion', 'falsification_boundary']:
            fails.append(cid + ' steps kinds 不符: %s' % kinds)
        s1 = ch['steps'][0]
        if s1.get('contracts') != (cby[cid].get('parents') or []): fails.append(cid + ' references != parents')
        s3 = ch['steps'][2]
        if not s3.get('formal_statement'): fails.append(cid + ' 缺 formal_statement')
        if s3.get('lean', {}).get('exit') != 0: fails.append(cid + ' lean exit != 0')
        if not s3.get('lean', {}).get('theorem_names'): fails.append(cid + ' 无 lean theorem_names')
        s4 = ch['steps'][3]
        if not s4.get('falsification_condition') or not s4.get('outside_scope'): fails.append(cid + ' boundary 空')
        if list(ch.get('coupling_edges') or []) != list(cby[cid].get('coupling_refs') or []): fails.append(cid + ' coupling_edges != coupling_refs')
    print('chains=%d with_steps=%d with_coupling=%d' % (len(chains), sum(1 for c in chains if len(c.get('steps', [])) == 4), sum(1 for c in chains if c.get('coupling_edges'))))
    print('FAILS:', len(fails))
    for f in fails: print('  ', f)
    print('REASONING VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
