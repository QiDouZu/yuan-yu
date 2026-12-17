#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_explanations.py — 校验 EXPLAIN/1（解释层：假设模型+推导+正例/反例）"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    fails = []
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    ex = json.load(open(os.path.join(HERE, 'explanations.json'), encoding='utf-8'))
    entries = {e['id']: e for e in ex.get('entries', [])}
    ids = [c['id'] for c in data['contracts']]
    if set(entries) != set(ids): fails.append('entries 集合 != contracts 集合')
    for cid in ids:
        e = entries.get(cid)
        if not e: continue
        st = e['status']
        am = e['assumption_model']
        if not am.get('assumptions') and e.get('kind') != 'rejected': fails.append(cid + ' assumptions 空')
        if not am.get('domain') or not am.get('outside'): fails.append(cid + ' scope 空')
        if st == 'proven':
            if not e.get('positive_example'): fails.append(cid + ' proven 缺正例说明')
            if not e.get('proof_explanation'): fails.append(cid + ' proven 缺证明说明')
            if not e['derivation'].get('proofs'): fails.append(cid + ' proven 缺 Lean 证明块')
            if not am.get('lean'): fails.append(cid + ' proven 缺 Lean 假设模型')
            for p in e['derivation'].get('proofs', []):
                if not p.get('tactics') and p.get('proof_style') != 'term': fails.append(cid + ' proof 无 tactic 且非 term-style: ' + p.get('theorem', '?'))
                if not (p.get('start_line', 0) <= p.get('end_line', -1)): fails.append(cid + ' proof 行范围坏')
        if st == 'falsified':
            if not (e.get('counterexample') or (e.get('refutation_explanation') and '不可证伪' in e['refutation_explanation'])):
                fails.append(cid + ' falsified 缺反例/拒收说明')
            if not e.get('refutation_explanation'): fails.append(cid + ' falsified 缺证伪说明')
        if st in ('blocked', 'open') and not e.get('blocker', {}).get('detail'): fails.append(cid + ' blocked/open 缺 blocker.detail 说明')
        if e.get('gaps'): fails.append(cid + ' 有 gaps: %s' % e['gaps'])
    c = ex.get('counts', {})
    print('entries=%d proven_with_proof=%d positive=%d counterexample=%d gaps_entries=%d' % (len(entries), c.get('proven_with_proof', 0), c.get('with_positive_example', 0), c.get('with_counterexample', 0), c.get('entries_with_gaps', 0)))
    print('FAILS:', len(fails))
    for f in fails[:30]: print('  ', f)
    print('EXPLANATIONS VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
