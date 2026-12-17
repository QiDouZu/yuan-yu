#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""propose_couplings.py — 候选耦合提案器 v2（CANDIDATE/2）：按「近似结构」三个维度找定理间关系

用户口径（阿余 2026-12-18）：耦合 = 定理间存在近似结构；看三维：
  model_conditions    同样假设的模型条件：共享 typeclasses / model_tags / hypotheses 类型
  derivation_process  同样推导过程：共享 tactics / lemmas_used / proof_style
  location            同样的定理定位：同文件 / 同目录 / 同契约层（来自 shape index 的 file,line）
另保留 shape_similarity（旧特征 Jaccard：s/m/t/l/c）作辅助分。

只提案：输出 audit/contract/coupling_candidates.json（CANDIDATE/2），status=candidate，不是 proven。
排除：已有 parents/connects、已登记耦合边、同名定理、纯通用 Mathlib 重叠的弱线索。
升级：补 exit 0 的联合见证定理才写入 coupling/<chain>.json。
"""
import json, os, sys
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '2026-12-18'
GENERIC = {'l:Real.', 'l:Real.log', 'l:Real.exp', 'l:Real.sin', 'l:Real.cos', 'l:Real.pi', 'l:Fintype', 'l:Fintype.', 'c:E', 'c:p', 'c:k'}
WEIGHTS = {'model_conditions': 0.4, 'derivation_process': 0.3, 'location': 0.3}

def shape_feats(e):
    s = set()
    for x in e.get('conclusion_shape', []): s.add('s:' + x)
    for x in e.get('model_tags', []): s.add('m:' + x)
    for x in e.get('typeclasses', []): s.add('t:' + x)
    for x in e.get('mathlib_hits', []): s.add('l:' + x)
    for x in e.get('project_constants', []): s.add('c:' + x)
    return s

def jacc(a, b):
    if not a or not b: return 0.0
    u = a | b
    return round(len(a & b) / len(u), 3) if u else 0.0

def dims_for(ea, eb, pa, pb):
    ma = set('tc:' + x for x in ea.get('typeclasses', [])) | set('m:' + x for x in ea.get('model_tags', [])) | set('h:' + str(h.get('type', '')).strip() for h in ea.get('hypotheses', []))
    mb = set('tc:' + x for x in eb.get('typeclasses', [])) | set('m:' + x for x in eb.get('model_tags', [])) | set('h:' + str(h.get('type', '')).strip() for h in eb.get('hypotheses', []))
    da = set('tac:' + x for x in (pa or {}).get('tactics', [])) | set('lem:' + x for x in (pa or {}).get('lemmas_used', []))
    db = set('tac:' + x for x in (pb or {}).get('tactics', [])) | set('lem:' + x for x in (pb or {}).get('lemmas_used', []))
    fa, fb = ea.get('file', ''), eb.get('file', '')
    loc = 1.0 if fa == fb else (0.5 if fa.split('/')[0] == fb.split('/')[0] else 0.0)
    return {
        'model_conditions': {'score': jacc(ma, mb), 'shared': sorted(ma & mb), 'n_from': len(ma), 'n_to': len(mb)},
        'derivation_process': {'score': jacc(da, db), 'shared': sorted(da & db), 'style_from': (pa or {}).get('proof_style'), 'style_to': (pb or {}).get('proof_style')},
        'location': {'score': loc, 'same_file': fa == fb, 'file_from': fa, 'file_to': fb, 'line_from': ea.get('line'), 'line_to': eb.get('line')},
    }

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    idx = json.load(open(os.path.join(HERE, 'lean_shape_index.json'), encoding='utf-8'))
    fw = json.load(open(os.path.join(HERE, 'framework.json'), encoding='utf-8'))
    expl = json.load(open(os.path.join(HERE, 'explanations.json'), encoding='utf-8'))
    byname = {}
    for e in idx['entries']: byname.setdefault(e['name'], e)
    proof_by_thm = {}
    for ent in expl['entries']:
        for p in ent['derivation'].get('proofs', []): proof_by_thm.setdefault(p['theorem'], p)
    rel = set()
    for c in data['contracts']:
        for p in (c.get('parents') or []) + (c.get('connects') or []):
            rel.add(c['id'] + '|' + p); rel.add(p + '|' + c['id'])
    for ce in fw.get('coupling_edges', []):
        rel.add(ce['from'] + '|' + ce['to']); rel.add(ce['to'] + '|' + ce['from'])
    props = []
    for a, b in combinations(crit['cards'], 2):
        if (a['id'] + '|' + b['id']) in rel: continue
        best = None
        for na in a['L']['theorem_names']:
            ea = byname.get(na)
            if not ea: continue
            fa = shape_feats(ea)
            for nb in b['L']['theorem_names']:
                if na == nb: continue
                eb = byname.get(nb)
                if not eb: continue
                fb = shape_feats(eb)
                inter = fa & fb
                spec = [x for x in inter if (x.startswith('c:') or x.startswith('t:') or x.startswith('l:')) and x not in GENERIC]
                ns = sum(1 for x in inter if x.startswith('s:'))
                if not spec and ns < 3: continue
                sim = len(inter) / len(fa | fb)
                dims = dims_for(ea, eb, proof_by_thm.get(na), proof_by_thm.get(nb))
                struct = round(sum(WEIGHTS[k] * dims[k]['score'] for k in WEIGHTS), 3)
                cand = {'from': a['id'], 'to': b['id'], 'theorem_from': na, 'theorem_to': nb,
                        'shape_similarity': round(sim, 3), 'structural_score': struct, 'dims': dims,
                        'shared_features': sorted(inter), 'specific_shared': sorted(spec)}
                if best is None or (cand['structural_score'], cand['shape_similarity']) > (best['structural_score'], best['shape_similarity']):
                    best = cand
        if best: props.append(best)
    props.sort(key=lambda x: (-x['structural_score'], -x['shape_similarity'], x['from'], x['to']))
    for i, p in enumerate(props):
        p['candidate_id'] = 'CC-%03d' % (i + 1)
        p['status'] = 'candidate'
        p['next_step'] = '若近似结构成立：补一条 exit 0 的联合见证定理（同假设模型条件/同推导/同定位可作线索），再写入 audit/contract/coupling/<chain>.json；否则关闭。'
    out = {'schema': 'CANDIDATE/2', 'date': DATE,
           'note': '候选耦合提案（只提案；近似结构三维：model_conditions/derivation_process/location + shape_similarity 辅助）。不是证明、不是已登记耦合。升级须 Lean 见证 exit 0。',
           'weights': WEIGHTS,
           'count': len(props), 'candidates': props}
    with open(os.path.join(HERE, 'coupling_candidates.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('candidates=%d (CANDIDATE/2)' % len(props))
    for p in props[:10]:
        d = p['dims']
        print(' ', p['candidate_id'], 'struct=%.3f shape=%.2f' % (p['structural_score'], p['shape_similarity']), p['from'], '~', p['to'],
              '| model=%.2f der=%.2f loc=%.2f' % (d['model_conditions']['score'], d['derivation_process']['score'], d['location']['score']))
    return 0

if __name__ == '__main__':
    sys.exit(main())
