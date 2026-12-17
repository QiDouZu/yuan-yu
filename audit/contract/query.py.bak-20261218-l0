#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""query.py — 透明框架指回查询（读 framework.json / criteria.json / contracts.json）

用法：
  python audit/contract/query.py                      # 总览
  python audit/contract/query.py --id S3-observer      # 节点 + 判据卡 + 耦合边
  python audit/contract/query.py --theorem accel_exp   # 按 Lean 定理名查
  python audit/contract/query.py --corpus-class authority
  python audit/contract/query.py --status blocked
  python audit/contract/query.py --refs INT-observation-theory   # 依赖闭包（反向）
  python audit/contract/query.py --json ...            # 机读输出
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    return json.load(open(os.path.join(HERE, name), encoding='utf-8'))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--id'); ap.add_argument('--theorem'); ap.add_argument('--corpus-class')
    ap.add_argument('--status'); ap.add_argument('--refs'); ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    contracts = load('contracts.json')['contracts']; byid = {c['id']: c for c in contracts}
    crit = load('criteria.json'); cards = {c['id']: c for c in crit['cards']}
    fw = load('framework.json'); nodes = {n['id']: n for n in fw['nodes']}; cedges = fw.get('coupling_edges', [])

    def as_json(x):
        print(json.dumps(x, ensure_ascii=False, indent=1)); return 0

    if not any([a.id, a.theorem, a.corpus_class, a.status, a.refs]):
        s = {'nodes': len(nodes), 'cards': len(cards), 'edges': len(fw['edges']), 'coupling_edges': len(cedges),
             'by_status': fw['counts']['by_status'], 'dangling': len(fw['dangling_refs'])}
        if a.json: return as_json(s)
        print('透明框架 v0 · %d 节点 / %d 判据卡 / %d 边 / %d 耦合边' % (len(nodes), len(cards), len(fw['edges']), len(cedges)))
        print('状态:', fw['counts']['by_status'], ' 悬空引用:', len(fw['dangling_refs']))
        print('可用查询: --id / --theorem / --corpus-class / --status / --refs')
        return 0

    if a.theorem:
        hits = [cid for cid, card in cards.items() if a.theorem in card['L']['theorem_names'] or a.theorem in card['L']['raw']]
        if a.json: return as_json(hits)
        print('\n'.join(hits) if hits else '无命中: ' + a.theorem); return 0

    if a.corpus_class:
        hits = [c['id'] for c in contracts if a.corpus_class in (c.get('corpus_class') or [])]
        if a.json: return as_json(hits)
        print('corpus_class=%s → %d 条' % (a.corpus_class, len(hits))); print('\n'.join(hits)); return 0

    if a.status:
        hits = [c['id'] for c in contracts if c['status'] == a.status]
        if a.json: return as_json(hits)
        print('status=%s → %d 条' % (a.status, len(hits))); print('\n'.join(hits)); return 0

    if a.refs:
        # 反向依赖闭包：谁（直接/间接）引用了这个 id
        rev = {}
        for c in contracts:
            for p in (c.get('parents') or []) + (c.get('connects') or []):
                rev.setdefault(p, []).append(c['id'])
        seen = [a.refs]; q = [a.refs]
        while q:
            x = q.pop(0)
            for y in rev.get(x, []):
                if y not in seen: seen.append(y); q.append(y)
        if a.json: return as_json(seen)
        print('依赖闭包（引用 %s 的所有契约，%d）:' % (a.refs, len(seen))); print('\n'.join(seen)); return 0

    cid = a.id
    if cid not in byid: print('无此 id: ' + cid); return 1
    card = cards.get(cid)
    node = nodes[cid]
    info = {'node': node, 'contract': byid[cid], 'criteria_card': card,
            'coupling_edges': [ce for ce in cedges if cid in (ce['from'], ce['to'], ce['chain'])]}
    if a.json: return as_json(info)
    c = byid[cid]
    print('== %s [%s / %s] ==' % (cid, c['kind'], c['status']))
    print('claim:', c['claim'])
    print('corpus_class:', ', '.join(c['corpus_class']), '| scope:', c['scope']['regime'])
    print('  domain:', c['scope']['domain'])
    print('  outside:', c['scope']['outside'])
    print('provenance:', ', '.join(c['provenance']['origins']), '| anchor:', c['provenance']['anchor'])
    if card:
        print('P:', card['P']['statement'])
        print('H:', ' ; '.join(card['H']))
        print('F:', card['F']['condition'])
        print('L:', card['L']['raw'], '| names:', ', '.join(card['L']['theorem_names']), '| exit:', card['L']['exit'])
        print('S:', ' | '.join(card['S']['evidence']))
    else:
        print('(无判据卡：' + c['status'] + '；blocker=' + c['blocker']['kind'] + '；' + c['blocker']['detail'] + ')')
    ces = info['coupling_edges']
    if ces:
        print('耦合边:')
        for ce in ces:
            print('  %s: %s ↔ %s [%s/%s] shared=%s witness=%s@%s:%s' % (ce['id'], ce['from'], ce['to'], ce['type'], ce['witness_strength'], ce['shared_object'], ce['witness']['name'], ce['witness']['file'], ce['witness'].get('line')))
    return 0

if __name__ == '__main__':
    sys.exit(main())
