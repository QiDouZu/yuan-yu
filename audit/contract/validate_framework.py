#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_framework.py — 校验 FRAMEWORK/1 + CRITERIA/1 的完整性与指回。

检查：
  A. criteria.json：proven 32/32 有卡；非 proven 无卡；每卡 P/H/R/F/L/S 六件套非空；L 定理名在源文件按名命中；
  B. framework.json：节点数=契约数；每 proven 节点 has_criteria_card=true 且 theorem_names 非空；
     每条框架边两端节点存在；无孤儿判据（每张卡至少能指回一个 Lean 定理名 + evidence + scope）；
  C. 耦合边：端点 proven、见证 strength 字段存在、witness 在源文件命中；
  D. 对照：契约 coupling_refs ↔ 耦合边 双向一致。
输出 PASS/FAIL，退出码 0/1。
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    fails = []
    def fail(x): fails.append(x)
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    cs = data['contracts']; byid = {c['id']: c for c in cs}
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    fw = json.load(open(os.path.join(HERE, 'framework.json'), encoding='utf-8'))
    cards = {c['id']: c for c in crit['cards']}
    proven_ids = [c['id'] for c in cs if c['status'] == 'proven']
    if set(cards) != set(proven_ids): fail('criteria 卡集合 != proven 集合')
    for cid in proven_ids:
        card = cards.get(cid)
        if not card: fail('%s 缺判据卡' % cid); continue
        P = card.get('P', {}); H = card.get('H', []); R = card.get('R', {}); F = card.get('F', {}); L = card.get('L', {}); S = card.get('S', {})
        if not (str(P.get('claim','')).strip() and str(P.get('statement','')).strip()): fail('%s P 空' % cid)
        if not H: fail('%s H 空' % cid)
        if not (str(R.get('regime','')).strip() and str(R.get('domain','')).strip() and str(R.get('outside','')).strip()): fail('%s R 空' % cid)
        if not (str(F.get('condition','')).strip() and F.get('refutable') is True): fail('%s F 空/不可证伪' % cid)
        if not (L.get('exit') == 0 and L.get('theorem_names')): fail('%s L 空或 exit!=0' % cid)
        if not (S.get('evidence') and S.get('corpus_class') and S.get('origins') and str(S.get('anchor','')).strip()): fail('%s S 空' % cid)
        # 按名命中
        names = set(L.get('theorem_names') or [])
        for ref in L.get('refs', []):
            if ref.get('file'):
                p = os.path.join(ROOT, ref['file'].replace('/', os.sep))
                if not os.path.isfile(p): fail('%s L 文件缺 %s' % (cid, ref['file'])); continue
                txt = open(p, encoding='utf-8').read()
                for nm in ref.get('names', []):
                    if nm not in names: fail('%s L 名字未汇总 %s' % (cid, nm))
                    if not re.search(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def)\s+' + re.escape(nm) + r'\b', txt, re.M):
                        fail('%s L 名字未命中 %s @ %s' % (cid, nm, ref['file']))
    for cid in cards:
        if cid not in proven_ids: fail('非 proven 却有卡: ' + cid)

    # framework
    if fw.get('schema') != 'FRAMEWORK/1': fail('framework schema != FRAMEWORK/1')
    nodes = {n['id']: n for n in fw.get('nodes', [])}
    if set(nodes) != set(byid): fail('framework 节点集合 != 契约集合')
    if len(fw.get('nodes', [])) != len(cs): fail('framework 节点数 != %d' % len(cs))
    for cid, n in nodes.items():
        if n['status'] == 'proven':
            if not n.get('has_criteria_card'): fail('%s proven 但无判据卡' % cid)
            if not n.get('theorem_names'): fail('%s proven 但无定理名（孤儿判据）' % cid)
        if n.get('status') != byid[cid]['status']: fail('%s 状态漂移' % cid)
    for e in fw.get('edges', []):
        if e['from'] not in nodes or e['to'] not in nodes: fail('framework 边端点缺: %s->%s' % (e.get('from'), e.get('to')))
    for d in fw.get('dangling_refs', []):
        if d['to'] in nodes: fail('dangling 列表包含已存在节点: %s' % d['to'])

    # coupling
    for ce in fw.get('coupling_edges', []):
        if byid.get(ce['from'], {}).get('status') != 'proven' or byid.get(ce['to'], {}).get('status') != 'proven':
            fail('耦合边 %s 端点非 proven' % ce['id'])
        if ce.get('witness_strength') not in ('substantive', 'definitional'):
            fail('耦合边 %s 缺 witness_strength' % ce['id'])
        w = ce.get('witness') or {}
        p = os.path.join(ROOT, str(w.get('file', '')).replace('/', os.sep))
        if not os.path.isfile(p): fail('耦合边 %s witness 文件缺' % ce['id']); continue
        if not re.search(r'^\s*(?:theorem|lemma)\s+' + re.escape(str(w.get('name',''))) + r'\b', open(p, encoding='utf-8').read(), re.M):
            fail('耦合边 %s witness 未命中' % ce['id'])
        for end in (ce['from'], ce['to'], ce['chain']):
            if ce['id'] not in (byid[end].get('coupling_refs') or []): fail('耦合边 %s 未登记到 %s.coupling_refs' % (ce['id'], end))
    for cid, c in byid.items():
        for eid in (c.get('coupling_refs') or []):
            if eid not in {ce['id'] for ce in fw.get('coupling_edges', [])}: fail('%s.coupling_refs 指向未登记边 %s' % (cid, eid))

    # 统计
    print('criteria cards=%d proven=%d' % (len(cards), len(proven_ids)))
    print('framework nodes=%d edges=%d dangling=%d coupling_edges=%d' % (len(nodes), len(fw.get('edges', [])), len(fw.get('dangling_refs', [])), len(fw.get('coupling_edges', []))))
    print('coupling witness strengths:', {s: sum(1 for ce in fw.get('coupling_edges', []) if ce.get('witness_strength') == s) for s in ('substantive', 'definitional')})
    print('FAILS:', len(fails))
    for f in fails[:30]: print('  ', f)
    print('FRAMEWORK VALIDATION:', 'PASS' if not fails else 'FAIL')
    return 0 if not fails else 1

if __name__ == '__main__':
    sys.exit(main())
