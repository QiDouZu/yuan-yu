#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_proposals.py — 校验 TICKET/1（重蒸馏票据）+ CANDIDATE/1（候选耦合）"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    fails = []
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    fw = json.load(open(os.path.join(HERE, 'framework.json'), encoding='utf-8'))
    byid = {c['id']: c for c in data['contracts']}
    tk = json.load(open(os.path.join(HERE, 'redrill_tickets.json'), encoding='utf-8'))
    cc = json.load(open(os.path.join(HERE, 'coupling_candidates.json'), encoding='utf-8'))
    if tk.get('schema') != 'TICKET/1': fails.append('ticket schema')
    if qc := (tk.get('count') != len(tk.get('tickets', []))): fails.append('ticket count')
    for t in tk.get('tickets', []):
        if t.get('auto_apply') is not False: fails.append(t['ticket_id'] + ' auto_apply 必须 false')
        if t.get('needs_human') is not True: fails.append(t['ticket_id'] + ' needs_human 必须 true')
        c = byid.get(t['contract'])
        if not c: fails.append(t['ticket_id'] + ' 指向不存在契约'); continue
        if c['status'] not in ('blocked', 'open'): fails.append(t['ticket_id'] + ' 目标状态已不是 blocked/open: ' + c['status'])
        if not t.get('signal'): fails.append(t['ticket_id'] + ' signal 空')
    if cc.get('schema') != 'CANDIDATE/2': fails.append('candidate schema')
    if cc.get('count') != len(cc.get('candidates', [])): fails.append('candidate count')
    rel = set()
    for c in data['contracts']:
        for p in (c.get('parents') or []) + (c.get('connects') or []):
            rel.add(c['id'] + '|' + p); rel.add(p + '|' + c['id'])
    for ce in fw.get('coupling_edges', []):
        rel.add(ce['from'] + '|' + ce['to']); rel.add(ce['to'] + '|' + ce['from'])
    for x in cc.get('candidates', []):
        if x.get('status') != 'candidate': fails.append(x['candidate_id'] + ' status 必须 candidate')
        if byid.get(x['from'], {}).get('status') != 'proven' or byid.get(x['to'], {}).get('status') != 'proven': fails.append(x['candidate_id'] + ' 端点非 proven')
        if (x['from'] + '|' + x['to']) in rel: fails.append(x['candidate_id'] + ' 与已有关系重复')
        if not (0 <= x.get('shape_similarity', -1) <= 1): fails.append(x['candidate_id'] + ' shape_similarity 越界')
        if not x.get('shared_features'): fails.append(x['candidate_id'] + ' shared_features 空')
        dims = x.get('dims') or {}
        for k in ('model_conditions', 'derivation_process', 'location'):
            if k not in dims: fails.append(x['candidate_id'] + ' dims 缺 ' + k); continue
            sc = dims[k].get('score')
            if not (isinstance(sc, (int, float)) and 0 <= sc <= 1): fails.append(x['candidate_id'] + ' dims.' + k + '.score 越界')
        if not (0 <= x.get('structural_score', -1) <= 1): fails.append(x['candidate_id'] + ' structural_score 越界')
    print('tickets=%d | candidates=%d' % (len(tk.get('tickets', [])), len(cc.get('candidates', []))))
    print('FAILS:', len(fails))
    for f in fails[:20]: print('  ', f)
    print('PROPOSALS VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
