#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_framework.py — P4 透明框架 v0：nodes + edges 机读图（FRAMEWORK/1）

输入：audit/contract/contracts.json (CONTRACT/3) + criteria.json (CRITERIA/1) + coupling/*.json
输出：audit/contract/framework.json
用法： python audit/contract/build_framework.py
"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '2026-12-18'

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    cards = {c['id']: c for c in crit['cards']}
    cs = data['contracts']
    idset = set(c['id'] for c in cs)
    nodes = []
    for c in cs:
        card = cards.get(c['id'])
        nodes.append({
            'id': c['id'], 'kind': c['kind'], 'status': c['status'],
            'blocker': c['blocker']['kind'], 'claim': c['claim'],
            'corpus_class': c['corpus_class'], 'scope_regime': c['scope']['regime'],
            'has_criteria_card': card is not None,
            'theorem_names': card['L']['theorem_names'] if card else [],
            'lean_raw': card['L']['raw'] if card else None,
            'coupling_refs': c.get('coupling_refs') or [],
            'parents': c.get('parents') or [], 'connects': c.get('connects') or [],
        })
    edges = []
    dangling = []
    for c in cs:
        for kind, arr in (('parents', c.get('parents') or []), ('connects', c.get('connects') or [])):
            for t in arr:
                if t in idset:
                    edges.append({'from': c['id'], 'to': t, 'kind': kind, 'target_status': next(x for x in cs if x['id'] == t)['status']})
                else:
                    dangling.append({'from': c['id'], 'to': t, 'kind': kind})
    cedges = []
    for fp in sorted(glob.glob(os.path.join(HERE, 'coupling', '*.json'))):
        cf = json.load(open(fp, encoding='utf-8'))
        for e in cf['edges']:
            cedges.append({'id': e['id'], 'from': e['from'], 'to': e['to'], 'type': e['type'],
                           'shared_object': e['shared_object'], 'witness': e['witness'],
                           'witness_strength': e.get('witness_strength', 'unspecified'),
                           'status': e['status'], 'chain': cf['chain']})
    fw = {
        'schema': 'FRAMEWORK/1', 'date': DATE,
        'note': '透明框架 v0：节点=契约（%d），边=契约台账 parents/connects + 耦合记录；判据卡见 criteria.json。只读派生，不改任何状态。' % len(nodes),
        'counts': {'nodes': len(nodes), 'cards': len(cards), 'edges': len(edges), 'dangling': len(dangling), 'coupling_edges': len(cedges),
                   'by_status': {s: sum(1 for n in nodes if n['status'] == s) for s in ('proven', 'blocked', 'open', 'falsified')}},
        'nodes': nodes, 'edges': edges, 'dangling_refs': dangling, 'coupling_edges': cedges,
    }
    with open(os.path.join(HERE, 'framework.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(fw, f, ensure_ascii=False, indent=1); f.write('\n')
    print('framework nodes=%d edges=%d dangling=%d coupling_edges=%d cards=%d' % (len(nodes), len(edges), len(dangling), len(cedges), len(cards)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
