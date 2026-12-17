#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_derivation_records.py — 把现有 Lean 形式翻译成「推导记录形式」（DERIVATIONS/1 + LEAN_FORMS/1）

口径（阿余 2026-12-18）：推导记录是主体——命题 P / 假设 H / 规则 R / 结论 C / 边界 / 证伪 / 正反例。
Lean 产物不降级：它是「一次形式化推导的参考」，把它的命题、假设、规则、结论用同一四段式表述出来
（外部推导过程的内部化显示）。

产出：
  audit/contract/derivation_records.json   DERIVATIONS/1 — 49 条契约的推导记录（proven 34 条为四段式+正例；非 proven 给 claim/boundary/blocker）
  audit/contract/lean_forms.json            LEAN_FORMS/1  — 547 条 shape index 定理/引理的形式化参考四段式：P/H/R/C
  audit/contract/DERIVATIONS_推导记录索引_20261218.md  人读索引
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    ex = json.load(open(os.path.join(HERE, 'explanations.json'), encoding='utf-8'))
    idx = json.load(open(os.path.join(HERE, 'lean_shape_index.json'), encoding='utf-8'))
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    byname = {}
    for e in idx['entries']:
        byname.setdefault(e['name'], e)
    proof_by_thm = {}
    for ent in ex['entries']:
        for p in ent['derivation'].get('proofs', []):
            proof_by_thm.setdefault(p['theorem'], p)
    cards = {c['id']: c for c in crit['cards']}

    # ---- LEAN_FORMS: all 547 entries ----
    forms = []
    for e in idx['entries']:
        p = proof_by_thm.get(e['name'])
        forms.append({
            'name': e['name'], 'kind': e.get('kind'), 'file': e['file'], 'line': e['line'],
            'P': {'conclusion': e.get('conclusion', ''), 'shape': e.get('conclusion_shape', [])},
            'H': {'binders': e.get('binders', ''), 'hypotheses': e.get('hypotheses', []),
                  'typeclasses': e.get('typeclasses', []), 'model_tags': e.get('model_tags', [])},
            'R': ({'tactics': p.get('tactics', []), 'proof_style': p.get('proof_style', 'term'),
                   'lemmas_used': p.get('lemmas_used', []), 'mathlib_hits': p.get('mathlib_hits', []),
                   'proof_lines': [p.get('start_line'), p.get('end_line')]} if p else None),
            'C': e.get('conclusion', ''),
            'reference_only': True,
        })
    lf = {'schema': 'LEAN_FORMS/1', 'date': '2026-12-18',
          'note': '把 Lean 形式翻译成推导记录四段式（P 结论 / H 假设=binders+hypotheses+typeclasses / R 规则=tactics+lemmas_used+mathlib_hits / C 结论）。参考用，不是门槛。R 为 null 表示未从该条 proof block 抽取（非本次契约定理）。',
          'count': len(forms), 'entries': forms}
    with open(os.path.join(HERE, 'lean_forms.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(lf, f, ensure_ascii=False, indent=1); f.write('\n')

    # ---- DERIVATIONS: per contract ----
    recs = []
    ex_by_id = {e['id']: e for e in ex['entries']}
    for c in data['contracts']:
        cid = c['id']; e = ex_by_id.get(cid); card = cards.get(cid); r = {'id': cid, 'status': c['status'], 'kind': c['kind']}
        r['P'] = {'claim': c.get('claim', ''), 'statement': c.get('theorem_annotation', {}).get('statement', '')}
        r['H'] = {'assumptions': c.get('assumptions') or [], 'scope_regime': (c.get('scope') or {}).get('regime'),
                  'scope_domain': (c.get('scope') or {}).get('domain'), 'scope_outside': (c.get('scope') or {}).get('outside')}
        if card:
            ths = []
            for nm in card['L']['theorem_names']:
                sh = byname.get(nm, {}); pr = proof_by_thm.get(nm)
                ths.append({'theorem': nm, 'file': sh.get('file') if sh else None, 'line': sh.get('line') if sh else None,
                            'P': sh.get('conclusion') if sh else None,
                            'H': ({'binders': sh.get('binders'), 'hypotheses': sh.get('hypotheses'), 'typeclasses': sh.get('typeclasses'), 'model_tags': sh.get('model_tags')} if sh else None),
                            'R': ({'tactics': pr.get('tactics', []), 'proof_style': pr.get('proof_style'), 'lemmas_used': pr.get('lemmas_used', []), 'mathlib_hits': pr.get('mathlib_hits', [])} if pr else None),
                            'C': sh.get('conclusion') if sh else None})
            r['lean_forms'] = ths
        r['boundary'] = (e or {}).get('boundary', '')
        r['falsification'] = c.get('falsification', {})
        r['positive_example'] = (e or {}).get('positive_example')
        r['counterexample'] = (e or {}).get('counterexample')
        r['blocker'] = {'kind': c['blocker']['kind'], 'detail': c['blocker']['detail'], 'discharge_path': c['blocker']['discharge_path']}
        r['rules_from_lean'] = '形式化参考：见 lean_forms[*].R（tactics/lemmas）。推导本体的规则 R 需人读复核。'
        recs.append(r)
    out = {'schema': 'DERIVATIONS/1', 'date': '2026-12-18',
           'note': '推导记录（主产物）从 explanations + contracts + criteria 派生：P 命题 / H 假设与范围 / L 形式化参考（Lean 的 P/H/R/C）/ 边界 / 证伪 / 正例反例 / blocker。',
           'count': len(recs), 'with_lean_forms': sum(1 for r in recs if r.get('lean_forms')), 'records': recs}
    with open(os.path.join(HERE, 'derivation_records.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')

    md = ['# 推导记录索引（DERIVATIONS/1 · 2026-12-18）', '',
          '> 推导记录是主体：命题 P → 假设 H → 规则 R（形式化参考的 tactics/引理）→ 结论 C → 边界 → 证伪 → 正例/反例。Lean 四段式参考（lean_forms.json）是把现有形式翻译成同一形式。', '']
    md.append('| id | 命题（节选） | 形式化参考（命题 → 假设 → 规则 → 结论） | 边界 | 正例/反例 |')
    md.append('|---|---|---|---|---|')
    def cut(x, n):
        x = str(x or '').replace('|', '／').replace('\n', ' ')
        return x if len(x) <= n else x[:n-1] + '…'
    for r in recs:
        if r['status'] != 'proven':
            continue
        ths = r.get('lean_forms') or []
        if ths:
            t = ths[0]
            h = t.get('H') or {}
            rr = t.get('R') or {}
            formal = '%s ⇐ [%s] %s ⇒ %s' % (cut(t.get('P'), 70), cut(h.get('binders'), 30), ('tactics: ' + ','.join(rr.get('tactics') or []) if rr else 'proof: n/a'), cut(t.get('C'), 30))
        else:
            formal = '—'
        md.append('| %s | %s | %s | %s | %s |' % (r['id'], cut(r['P']['claim'], 42), cut(formal, 150), cut(r['boundary'], 36), cut((r.get('positive_example') or {}).get('text') or ('反例:' + ((r.get('counterexample') or {}).get('text') or '')), 40)))
    md.append('')
    md.append('> 非 proven 的 15 条：claim/boundary/blocker 已带（见 derivation_records.json），不做四段式证明——它们本来就没有 Lean 定理。')
    with open(os.path.join(HERE, 'DERIVATIONS_推导记录索引_20261218.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')
    print('derivation_records=%d with_lean_forms=%d; lean_forms=%d (with R=%d)' % (len(recs), out['with_lean_forms'], len(forms), sum(1 for x in forms if x['R'])))
    return 0

if __name__ == '__main__':
    sys.exit(main())
