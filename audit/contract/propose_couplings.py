#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""propose_couplings.py — 候选耦合提案器（CANDIDATE/1，只提案、不算 proven）

用 lean_shape_index.json 的定理特征（结论形状 s: / 模型 m: / 类型类 t: / Mathlib 命中 l: / 项目常量 c:）
在 proven 契约之间找「形状相似」的候选对：
  - 排除：已登记依赖边（parents/connects 任一方向）与已登记耦合边（coupling_edges）；
  - 排除同一条定理（同名）；排除只有通用 Mathlib 命中（Real./Real.log/Real.exp/...）的弱重叠；
  - 触发：共享具体常量/类型类/非通用 Mathlib（至少 1 个），或共享 ≥3 个结论形状标签；
  - 分数：Jaccard(features(a), features(b))，取两契约之间最高分的定理对。
输出 audit/contract/coupling_candidates.json（CANDIDATE/1）。
边界：候选只给线索，不是耦合；升级为耦合边须补 Lean 见证 exit 0（见 validate_framework / COUPLING/1）。
"""
import json, os, sys
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '2026-12-18'
GENERIC = {'l:Real.', 'l:Real.log', 'l:Real.exp', 'l:Real.sin', 'l:Real.cos', 'l:Real.pi', 'l:Fintype', 'l:Fintype.', 'c:E', 'c:p', 'c:k'}

def feats(e):
    s = set()
    for x in e.get('conclusion_shape', []): s.add('s:' + x)
    for x in e.get('model_tags', []): s.add('m:' + x)
    for x in e.get('typeclasses', []): s.add('t:' + x)
    for x in e.get('mathlib_hits', []): s.add('l:' + x)
    for x in e.get('project_constants', []): s.add('c:' + x)
    return s

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    idx = json.load(open(os.path.join(HERE, 'lean_shape_index.json'), encoding='utf-8'))
    fw = json.load(open(os.path.join(HERE, 'framework.json'), encoding='utf-8'))
    byname = {}
    for e in idx['entries']:
        byname.setdefault(e['name'], e)
    rel = set()
    for c in data['contracts']:
        for p in (c.get('parents') or []) + (c.get('connects') or []):
            rel.add(c['id'] + '|' + p); rel.add(p + '|' + c['id'])
    for ce in fw.get('coupling_edges', []):
        rel.add(ce['from'] + '|' + ce['to']); rel.add(ce['to'] + '|' + ce['from'])
    cards = crit['cards']
    props = []
    for a, b in combinations(cards, 2):
        if (a['id'] + '|' + b['id']) in rel: continue
        best = None
        for na in a['L']['theorem_names']:
            ea = byname.get(na)
            if not ea: continue
            fa = feats(ea)
            for nb in b['L']['theorem_names']:
                if na == nb: continue
                eb = byname.get(nb)
                if not eb: continue
                fb = feats(eb)
                inter = fa & fb
                spec = [x for x in inter if (x.startswith('c:') or x.startswith('t:') or x.startswith('l:')) and x not in GENERIC]
                ns = sum(1 for x in inter if x.startswith('s:'))
                if not spec and ns < 3: continue
                score = len(inter) / len(fa | fb)
                if best is None or score > best['score']:
                    best = {'from': a['id'], 'to': b['id'], 'theorem_from': na, 'theorem_to': nb,
                            'score': round(score, 3), 'shared_features': sorted(inter), 'specific_shared': sorted(spec)}
        if best: props.append(best)
    props.sort(key=lambda x: (-x['score'], x['from'], x['to']))
    for i, p in enumerate(props):
        p['candidate_id'] = 'CC-%03d' % (i + 1)
        p['status'] = 'candidate'
        p['next_step'] = '若形似成立：补一条 exit 0 的联合见证定理，再写入 audit/contract/coupling/<chain>.json；否则关闭。'
    out = {'schema': 'CANDIDATE/1', 'date': DATE,
           'note': '候选耦合提案（只提案；来自形状索引的特征 Jaccard 相似，不是证明/不是已登记耦合）。排除既有 parents/connects 与已登记耦合边、同名定理、纯通用 Mathlib 重叠。',
           'count': len(props), 'thresholds': {'specific_shared_min': 1, 'or_shared_shape_tags_min': 3},
           'candidates': props}
    with open(os.path.join(HERE, 'coupling_candidates.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('candidates=%d' % len(props))
    for p in props[:12]:
        print(' ', p['candidate_id'], p['score'], p['from'], p['theorem_from'], '~', p['to'], p['theorem_to'], p['specific_shared'][:4])
    return 0

if __name__ == '__main__':
    sys.exit(main())
