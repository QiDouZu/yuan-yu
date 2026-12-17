#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""query.py — 透明框架指回查询（v2：契约/判据 + Lean 形状筛选）

契约/判据查询：
  python audit/contract/query.py                       # 总览
  python audit/contract/query.py --id S3-observer       # 节点 + 判据卡 + 耦合边
  python audit/contract/query.py --theorem accel_exp    # 判据卡里按 Lean 定理名查（精确）
  python audit/contract/query.py --corpus-class authority
  python audit/contract/query.py --status blocked
  python audit/contract/query.py --refs INT-observation-theory   # 反向依赖闭包

Lean 形状筛选（读 lean_shape_index.json，启发式语法索引，不是语义等价）：
  --shape iff,eq            结论形状同时含这些标签（可选：iff/and/exists/forall/implies/ineq/eq/mem/other）
  --model real              模型形式标签（real/rat/nat/bool/finn/simplicial/hilbert/complex/measure）
  --mathlib Real.exp        文本命中该 Mathlib 名（在 mathlib_hits 或陈述文本中）
  --const structCoupling    陈述里出现的项目常量（函数/结构名）
  --hyp hKr                 假设名或其类型含该子串
  --like phase_lock_iff     按特征（形状/模型/类型类/常量/Mathlib 命中）重叠度找相似定理（候选，不是已证等价）
  --limit 20                形状查询最多显示条数
所有查询可加 --json 机读输出；形状查询可与 --model/--shape/--mathlib/--const/--hyp 组合。
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    return json.load(open(os.path.join(HERE, name), encoding='utf-8'))

def features(e):
    f = set()
    for x in e.get('conclusion_shape', []): f.add('s:' + x)
    for x in e.get('model_tags', []): f.add('m:' + x)
    for x in e.get('typeclasses', []): f.add('t:' + x)
    for x in e.get('mathlib_hits', []): f.add('l:' + x)
    for x in e.get('project_constants', []): f.add('c:' + x)
    return f

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--id'); ap.add_argument('--theorem'); ap.add_argument('--corpus-class')
    ap.add_argument('--status'); ap.add_argument('--refs'); ap.add_argument('--json', action='store_true')
    ap.add_argument('--shape'); ap.add_argument('--model'); ap.add_argument('--mathlib')
    ap.add_argument('--const'); ap.add_argument('--hyp'); ap.add_argument('--like')
    ap.add_argument('--limit', type=int, default=25)
    ap.add_argument('--ref-kind'); ap.add_argument('--refs-of'); ap.add_argument('--ref-summary', action='store_true'); ap.add_argument('--unresolved-refs', action='store_true'); ap.add_argument('--ref-atom')
    ap.add_argument('--chain'); ap.add_argument('--chains', action='store_true')
    ap.add_argument('--explain')
    ap.add_argument('--tickets', action='store_true'); ap.add_argument('--candidates', action='store_true')
    ap.add_argument('--derivation'); ap.add_argument('--derivations', action='store_true'); ap.add_argument('--lean-form')
    a = ap.parse_args()
    contracts = load('contracts.json')['contracts']; byid = {c['id']: c for c in contracts}
    crit = load('criteria.json'); cards = {c['id']: c for c in crit['cards']}
    fw = load('framework.json'); nodes = {n['id']: n for n in fw['nodes']}; cedges = fw.get('coupling_edges', [])

    def as_json(x):
        print(json.dumps(x, ensure_ascii=False, indent=1)); return 0

    if a.derivations or a.derivation or a.lean_form:
        dr = load('derivation_records.json'); recs = {r['id']: r for r in dr['records']}
        if a.lean_form:
            lf = load('lean_forms.json'); e = next((x for x in lf['entries'] if x['name'] == a.lean_form), None)
            if not e: print('无此 lean form: ' + a.lean_form); return 1
            if a.json: return as_json(e)
            print('== LEAN FORM %s (%s) %s:%s ==' % (e['name'], e.get('kind'), e['file'], e['line']))
            print('P 结论:', e['P']['conclusion'][:300])
            print('H 假设: binders=%s | hyps=%s | typeclasses=%s | model_tags=%s' % (e['H'].get('binders'), e['H'].get('hypotheses'), e['H'].get('typeclasses'), e['H'].get('model_tags')))
            r = e.get('R') or {}
            print('R 规则: style=%s tactics=%s lemmas_used=%s mathlib_hits=%s' % (r.get('proof_style'), r.get('tactics'), r.get('lemmas_used'), r.get('mathlib_hits')))
            print('C 结论:', str(e.get('C'))[:200])
            return 0
        if a.derivations:
            if a.json: return as_json(dr)
            print('DERIVATIONS/1: %d 条记录（proven %d 含 lean_forms）' % (len(recs), sum(1 for r in recs.values() if r.get('lean_forms'))))
            for r in recs.values():
                n = len(r.get('lean_forms') or [])
                print('%-26s %-9s lean_forms=%d' % (r['id'], r['status'], n))
            return 0
        r = recs.get(a.derivation)
        if not r: print('无此 id: ' + a.derivation); return 1
        if a.json: return as_json(r)
        print('== DERIVATION %s [%s/%s] ==' % (r['id'], r['kind'], r['status']))
        print('P 命题:', r['P']['claim'])
        print('  statement:', str(r['P'].get('statement'))[:300])
        print('H 假设:', ' ; '.join(r['H'].get('assumptions') or []))
        print('  scope: %s | %s' % (r['H'].get('scope_regime'), str(r['H'].get('scope_domain'))[:200]))
        for t in r.get('lean_forms') or []:
            rr = t.get('R') or {}
            print('L 形式化参考 [%s] %s:%s' % (t['theorem'], t.get('file'), t.get('line')))
            print('   P:', str(t.get('P'))[:260])
            print('   H:', json.dumps(t.get('H'), ensure_ascii=False)[:260])
            print('   R: style=%s tactics=%s lemmas_used=%s' % (rr.get('proof_style'), rr.get('tactics'), rr.get('lemmas_used')))
            print('   C:', str(t.get('C'))[:200])
        print('边界:', str(r.get('boundary'))[:200])
        pe = r.get('positive_example') or {}; ce = r.get('counterexample') or {}
        if pe.get('text'): print('正例:', pe['text'][:220])
        if ce.get('text'): print('反例:', ce['text'][:220])
        print('证伪:', str((r.get('falsification') or {}).get('condition',''))[:200])
        return 0

    if a.tickets:
        tk = load('redrill_tickets.json')
        if a.json: return as_json(tk)
        print('TICKET/1: %d 张候选票（只提案，auto_apply=false）' % len(tk['tickets']))
        for t in tk['tickets']:
            print('%s | %s [%s] | rule=%s' % (t['ticket_id'], t['contract'], t['current_status'], t['rule']))
            for s in t.get('signal', []): print('    %s: …%s…' % (s['field'], s['quote']))
            print('    -> ' + t['suggested_action'])
        return 0
    if a.candidates:
        cc = load('coupling_candidates.json')
        if a.json: return as_json(cc)
        print('CANDIDATE/1: %d 条候选耦合（只是形状相似的线索，不是 proven）' % len(cc['candidates']))
        for x in cc['candidates'][:a.limit]:
            print('%s %.3f %s(%s) ~ %s(%s) | %s' % (x['candidate_id'], x['score'], x['from'], x['theorem_from'], x['to'], x['theorem_to'], ','.join(x['shared_features'])))
        return 0

    if a.explain:
        ex = load('explanations.json'); entries = {e['id']: e for e in ex['entries']}
        e = entries.get(a.explain)
        if not e: print('无此 id: ' + a.explain); return 1
        if a.json: return as_json(e)
        print('== EXPLAIN %s [%s / %s] ==' % (e['id'], e['kind'], e['status']))
        print('claim:', e['claim'])
        am = e['assumption_model']
        print('假设模型 (H / R):')
        print('  assumptions: ' + (' ; '.join(am.get('assumptions') or []) or '(无)'))
        print('  regime=%s | domain=%s' % (am.get('regime'), am.get('domain')))
        print('  outside=%s' % am.get('outside'))
        for l in am.get('lean', []):
            print('  Lean[%s] %s:%s' % (l['theorem'], l['file'], l['line']))
            print('    binders: ' + str(l.get('binders',''))[:240])
            print('    hyps: %s | typeclasses: %s | model_tags: %s' % (l.get('hypotheses'), l.get('typeclasses'), l.get('model_tags')))
        print('推导过程 (L):')
        for p in e['derivation'].get('proofs', []):
            print('  %s  [%s:%s-%s]  style=%s' % (p['theorem'], p['file'], p['start_line'], p['end_line'], p.get('proof_style')))
            print('    tactics: %s' % (','.join(p.get('tactics') or []) or '(term proof)'))
            print('    lemmas_used: %s' % (','.join(p.get('lemmas_used') or [])[:240] or '-'))
        if e.get('proof_explanation'): print('证明说明:', e['proof_explanation'])
        if e.get('refutation_explanation'): print('证伪说明:', e['refutation_explanation'])
        print('正例:', (e.get('positive_example') or {}).get('text', '(无)'))
        ce = e.get('counterexample')
        print('反例:', ce['text'] if ce else '(无)')
        print('分界:', e.get('boundary',''))
        print('blocker:', e.get('blocker',{}).get('kind'), '—', str(e.get('blocker',{}).get('detail',''))[:200])
        if e.get('gaps'): print('gaps:', e['gaps'])
        return 0

    if a.chain or a.chains:
        rs = load('reasoning.json')
        if a.chains:
            if a.json: return as_json(rs)
            print('REASONING/1: %d chains' % len(rs['chains']))
            for ch in rs['chains']:
                print('%s | %s | status=%s | coupling=%s(%d)' % (ch['id'], ch['short'], ch['status'], ch['coupling_status'], len(ch['coupling_edges'])))
            return 0
        ch = next((x for x in rs['chains'] if x['id'] == a.chain), None)
        if not ch: print('无此 chain: ' + a.chain); return 1
        if a.json: return as_json(ch)
        print('== REASONING %s · %s · status=%s ==' % (ch['id'], ch['short'], ch['status']))
        for s in ch['steps']:
            print('[%d] %s' % (s['step'], s['label']))
            print('    ' + str(s.get('text','')))
            if s['kind'] == 'layered_conclusion':
                print('    Lean: %s (exit %s) names=%s' % (s['lean'].get('file'), s['lean'].get('exit'), ','.join(s['lean'].get('theorem_names') or [])))
            if s['kind'] == 'falsification_boundary':
                print('    falsification: ' + str(s.get('falsification_condition',''))[:200])
                print('    blocker: %s — %s' % (s.get('blocker',{}).get('kind'), str(s.get('blocker',{}).get('detail',''))[:160]))
        print('coupling: %s -> %s' % (ch['coupling_status'], ','.join(ch['coupling_edges']) or 'none'))
        return 0

    if a.ref_summary or a.ref_kind or a.refs_of or a.unresolved_refs or a.ref_atom:
        rf = load('references.json'); refs = rf['refs']; t = rf['totals']
        if not any([a.ref_kind, a.refs_of, a.unresolved_refs, a.ref_atom]):
            if a.json: return as_json(t)
            print('REFERENCES/1: evidence strings=%d, atoms=%d (theorem=%d def=%d structure=%d), unresolved tokens=%d' % (t['evidence_strings'], t['atoms_resolved'], t['atoms_by_decl_kind'].get('theorem',0), t['atoms_by_decl_kind'].get('def',0), t['atoms_by_decl_kind'].get('structure',0), t['unresolved_tokens']))
            print('primary kinds:', t['by_primary'])
            print('any kinds:', t['by_kind_any'])
            return 0
        hits = refs
        if a.ref_kind: hits = [r for r in hits if a.ref_kind in r['kinds']]
        if a.refs_of: hits = [r for r in hits if r['contract'] == a.refs_of]
        if a.unresolved_refs: hits = [r for r in hits if r['unresolved_tokens']]
        if a.ref_atom: hits = [r for r in hits if any(x['name'] == a.ref_atom for x in r['atoms'])]
        if a.json: return as_json(hits)
        print('refs hit: %d' % len(hits))
        for r in hits[:a.limit * 20 if a.limit else 500]:
            ats = ','.join(x['name'] + ':' + x['decl_kind'] for x in r['atoms'])
            print('%s [%s] %s | atoms=%s%s' % (r['ref_id'], r['primary'], r['text'][:110], ats or '-', (' | unresolved=' + ','.join(r['unresolved_tokens'])) if r['unresolved_tokens'] else ''))
        return 0

    shape_mode = any([a.shape, a.model, a.mathlib, a.const, a.hyp, a.like])
    if shape_mode:
        idx = load('lean_shape_index.json')
        entries = idx['entries']
        name2contracts = {}
        for cid, card in cards.items():
            for nm in card['L']['theorem_names']:
                name2contracts.setdefault(nm, []).append(cid)
        hits = []
        base_feats = None
        base_name = None
        if a.like:
            base = next((e for e in entries if e['name'] == a.like), None)
            if not base: print('无此定理: ' + a.like); return 1
            base_feats = features(base); base_name = base['name']
        for e in entries:
            if a.shape:
                need = [x.strip() for x in a.shape.split(',') if x.strip()]
                if not all(x in e['conclusion_shape'] for x in need): continue
            if a.model:
                need = [x.strip() for x in a.model.split(',') if x.strip()]
                if not all(x in e['model_tags'] for x in need): continue
            if a.mathlib:
                hay = e.get('mathlib_hits', []) + [e.get('binders',''), e.get('conclusion','')]
                if not any(a.mathlib.lower() in str(h).lower() for h in hay): continue
            if a.const and not any(a.const.lower() in x.lower() for x in e.get('project_constants', [])): continue
            if a.hyp:
                hs = e.get('hypotheses', [])
                if not any(a.hyp.lower() in (h.get('name','') + ' ' + h.get('type','')).lower() for h in hs): continue
            item = dict(e)
            if base_feats is not None and e['name'] != base_name:
                fe = features(e)
                inter = fe & base_feats
                union = fe | base_feats
                if not inter: continue
                item['_score'] = round(len(inter) / len(union), 3)
                item['_shared'] = sorted(inter)
            hits.append(item)
        if base_feats is not None:
            hits.sort(key=lambda x: (-x.get('_score', 1.0), x['name']))
        else:
            hits.sort(key=lambda x: (x['file'], x['line']))
        shown = hits[:a.limit]
        if a.json:
            out = []
            for e in shown:
                d = {k: e[k] for k in ('name','kind','file','line','binders','conclusion','conclusion_shape','model_tags','typeclasses','mathlib_hits','project_constants','hypotheses')}
                if '_score' in e: d['score'] = e['_score']; d['shared_features'] = e['_shared']
                d['contracts'] = name2contracts.get(e['name'], [])
                out.append(d)
            return as_json({'index': 'lean_shape_index.json (SHAPE/1 heuristic)', 'hits': len(hits), 'shown': len(shown), 'entries': out})
        print('shape index: %d theorem/lemma (heuristic syntax index; candidates only, not semantic equality)' % len(entries))
        print('shape hits: %d (showing %d)' % (len(hits), len(shown)))
        for e in shown:
            line = '%s  [%s:%d]  shape=%s model=%s' % (e['name'], e['file'], e['line'], ','.join(e['conclusion_shape']), ','.join(e['model_tags']) or '-')
            if '_score' in e: line += '  score=%.2f shared=%s' % (e['_score'], ','.join(e['_shared']))
            cs_ = name2contracts.get(e['name'], [])
            if cs_: line += '  → ' + ','.join(cs_)
            print(line)
            if a.like or a.hyp or a.mathlib or a.const or a.shape or a.model:
                pass
        if a.like:
            print('note: --like is feature-overlap (shape tags/model tags/constants/mathlib hits), a CANDIDATE list only; equivalence/coupling needs a Lean witness.')
        return 0

    if not any([a.id, a.theorem, a.corpus_class, a.status, a.refs]):
        s = {'nodes': len(nodes), 'cards': len(cards), 'edges': len(fw['edges']), 'coupling_edges': len(cedges),
             'by_status': fw['counts']['by_status'], 'dangling': len(fw['dangling_refs'])}
        if a.json: return as_json(s)
        print('透明框架 v0 · %d 节点 / %d 判据卡 / %d 边 / %d 耦合边' % (len(nodes), len(cards), len(fw['edges']), len(cedges)))
        print('状态:', fw['counts']['by_status'], ' 悬空引用:', len(fw['dangling_refs']))
        print('契约查询: --id / --theorem / --corpus-class / --status / --refs')
        print('形状筛选: --shape / --model / --mathlib / --const / --hyp / --like')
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
    card = cards.get(cid); node = nodes[cid]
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
