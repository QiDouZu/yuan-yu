#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_derivation_md.py — 为每条 proven 契约生成一份「推导记录」Markdown（derivations/<id>.md）

来源：derivation_records.json（P/H/lean_forms P/H/R/C / boundary / falsification / positive_example）。
四段式：命题 P → 假设 H → 规则/步骤（形式化参考的 P ← H ⇒ R ⇒ C）→ 结论 C → 边界 → 证伪 → 正例。
说明：这三份手写样例（R_accel_lorentz / R_obs_proj / R_ln2_bridge）是另写的，本脚本为其余所有 proven 生成结构化记录（自动派生，非人工逐字审）。
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'derivations')

def main():
    dr = json.load(open(os.path.join(HERE, 'derivation_records.json'), encoding='utf-8'))
    ex = json.load(open(os.path.join(HERE, 'explanations.json'), encoding='utf-8'))
    exby = {e['id']: e for e in ex['entries']}
    n = 0
    for r in dr['records']:
        if r['status'] != 'proven':
            continue
        cid = r['id']; e = exby.get(cid, {})
        L = []
        L.append('# 推导记录 · %s' % cid)
        L.append('')
        L.append('> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。')
        L.append('')
        L.append('## 命题 P')
        L.append('')
        L.append(r['P'].get('claim', ''))
        if r['P'].get('statement'):
            L.append('')
            L.append('形式语句：' + str(r['P']['statement'])[:500])
        L.append('')
        L.append('## 假设 H（模型 / 范围）')
        L.append('')
        for a in (r['H'].get('assumptions') or []):
            L.append('- ' + a)
        L.append('')
        L.append('scope.regime: %s' % r['H'].get('scope_regime'))
        L.append('')
        L.append('domain: %s' % str(r['H'].get('scope_domain'))[:600])
        L.append('')
        L.append('## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）')
        L.append('')
        ths = r.get('lean_forms') or []
        if not ths:
            L.append('（本条无 Lean 形式化参考）')
        for t in ths:
            L.append('### %s（%s:%s）' % (t['theorem'], t.get('file'), t.get('line')))
            L.append('- P 命题：' + str(t.get('P'))[:600])
            H = t.get('H') or {}
            L.append('- H 假设：binders=%s；hypotheses=%s；typeclasses=%s；model_tags=%s' % (H.get('binders'), H.get('hypotheses'), H.get('typeclasses'), H.get('model_tags')))
            R = t.get('R') or {}
            L.append('- R 规则：style=%s；tactics=%s；lemmas_used=%s；mathlib_hits=%s' % (R.get('proof_style'), R.get('tactics'), R.get('lemmas_used'), R.get('mathlib_hits')))
            L.append('- C 结论：' + str(t.get('C'))[:600])
            L.append('')
        L.append('## 结论 C')
        L.append('')
        L.append(str(r['P'].get('statement', ''))[:700])
        L.append('')
        L.append('## 边界')
        L.append('')
        L.append(str(r.get('boundary', ''))[:800])
        L.append('')
        L.append('## 证伪条件')
        L.append('')
        L.append(str((r.get('falsification') or {}).get('condition', ''))[:600])
        L.append('')
        pe = r.get('positive_example') or {}
        if pe.get('text'):
            L.append('## 正例')
            L.append('')
            L.append(pe['text'])
            L.append('')
        ce = r.get('counterexample') or {}
        if ce.get('text'):
            L.append('## 反例')
            L.append('')
            L.append(ce['text'])
            L.append('')
        L.append('---')
        L.append('')
        L.append('Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。')
        open(os.path.join(D, cid + '.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
        n += 1
    # index
    idx = ['# 推导记录目录（derivations/）', '', '手写样例（3 份）：R_accel_lorentz.md / R_obs_proj.md / R_ln2_bridge.md', '', '全部 proven 契约的自动派生结构化记录（derivations/<id>.md）：', '']
    for r in dr['records']:
        if r['status'] == 'proven':
            idx.append('- [%s](%s.md) — %s' % (r['id'], r['id'], str(r['P'].get('claim',''))[:80]))
    open(os.path.join(D, 'INDEX.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(idx) + '\n')
    print('derivation_md generated=%d' % n)
    return 0

if __name__ == '__main__':
    sys.exit(main())
