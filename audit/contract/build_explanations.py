#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_explanations.py — 解释层（EXPLAIN/1）：给每条契约配「假设模型 + 推导过程 + 正例/反例说明」

输出 audit/contract/explanations.json：
  entries[]: {id, status, kind,
    claim,
    assumption_model: {assumptions[], regime, domain, outside, lean: [{theorem, file, line, binders, hypotheses, typeclasses, model_tags}]},
    derivation: {type: "lean_proof"|"reasoning_chain"|"none", proofs: [{theorem,file,line,start_line,end_line,tactics[],lemmas_used[],mathlib_hits[]}], chain_steps? },
    proof_explanation / refutation_explanation: str or null,
    positive_example: {text, source} or null,
    counterexample: {text, lean: "file:name:line", source} or null,
    boundary: str,
    gaps: [ ... 诚实列缺口 ]}

正例/反例：curated 手写条目（有据，可直接核对）；LEAN 抽 proof block + tactics + lemmas_used 机械抽取。
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

TACTICS = ['simp','ring','linarith','field_simp','exact','rw','induction','omega','norm_num','constructor','refine','calc','use','apply','unfold','subst','cases','rcases','obtain','positivity','ring_nf','simp_all','intro','ext','have']

# 正例（curated；每条可直接代入核对）
POSITIVE = {
 'S1-phase': '取 ω₁=ω₂=1, φ₁=φ₂=0：phaseDiff ≡ 0 恒定（同频 ⟺ 相位差恒定，正例）。',
 'S2-proj': 'E=ℝ²，U=x 轴，y=(3,4)：starProjection y=(3,0)，‖y‖²=25=9+16（勾股正例）；非单射例：proj(1,3)=2=proj(2,2)。',
 'S3-observer': '两观测者 extData 相同（ωe=1, φe=0）：obsReading 恒同 → 读数相等 ⟺ 外部数据相等。',
 'S4-accel': 'a=1, τ=1, ω₀=1：accelReading = e^{−1} = 1·exp(−1)。',
 'S5-entropy-max': 'p=1/2：binEntropy(1/2)=ln2 取最大（NL-06 数值核对）。',
 'S6-thermo': 'β=0：gibbsEntropy 0 E₀ E₁ = ln2（均匀）；细致平衡 p₁/p₀=exp(−β(E₁−E₀))。',
 'S7-dec': '任意 SimplicialObject X 与 n：objD X (n+1) ≫ objD X n = 0（任意维）。',
 'R-obs-entropy': 'ωs∈{0,1}、同一 ωe,φe：读数相同 → 后验=先验=1/2，自项熵 ln2 不减。',
 'R-ln2-bridge': 'Bell 约化 ρ_A=I/2（对角 1/2,1/2）：H2=ln2=读数熵。',
 'U1-omega-self': 'SelfModel：H_self=ℏ·ω_self·N；ω_s=0 与 ω_s=1 外部读数相同。',
 'U2-type2-to-type1': 'phiMis s e = e（不依赖 s）；readR(0,0)=readR(0,1)=0 而 (0,0)≠(0,1)（非单射）。',
 'EXT-hilbert': 'E=ℝ²，U=x 轴，y=(3,4)：‖y‖²=‖(3,0)‖²+‖(0,4)‖²。',
 'EXT-lorentz': 'u=1,t=1,x=0：minkowski_sq 保持；accel_exp(a=1,τ=1,ω₀=1)=e^{−1}；compose_tanh 合成。',
 'EXT-kuramoto': 'N+1 振子平均场恒等式；|ω|≤Kr ⟺ ω=Kr·sinθx（正例 ω=0→θx=0）。',
 'EXT-landauer-jaynes': 'T>0,k>0,ΔS_env=k·ln2,Q=T·ΔS_env：Q≥kTln2 取等。',
 'EXT-unruh': 'worldline_proper_time：x²−t²=1/a²（双曲世界线）；accel_exp toy。',
 'EXT-bell-vn': 'bellRhoA diag(1/2,1/2,0,0) → 熵 H2=ln2。',
 'EXT-gr': 'Γ=0（平坦）：geodesicAccel 0 v a = a；曲率 R≠0 时 geodesicCurved R v a ≠ a。',
 'HEB-struct-coupling': 'Z2 共享 Bool：structCoupling Bool Bool Bool z2QM z2DEC 的见证 (true,true)。',
 'YU-three-sides-shared': 'z2 见证 (true,true)；readR(0,0)=readR(0,1)=0；relDiff_shift 取 ω₁=2,ω₂=1,g=5 → 1=1。',
 'YU-emergence': 'discretePhase ω (t/n) n = ω·t（线性实例）。',
 'YU-cut-orthant': 'n=2：Fin 2→Bool 4 个卦限；x=(1,−1) 属符号 (+,−) 的卦限。',
 'YU-lossy-approx': 'n=2：2sin(π/4)=√2 < 2π/4≈1.5708。',
 'YU-recover-relative': '(a,b)=(1,2)：proj=3/2, rel=1 → lift(3/2,1)=(1,2)（couple_reconstructs）。',
 'YU-causal-chain': 'ObsState ωs=0,ωe=1,φs=0,φe=0：misRel≡0（无漂移）而 trueRel=t≠0；读数对 ωs 不敏感。',
 'YU-spacetime-default': 'n=2,k=1,c=1：couplingDist=1/(1+1)=1/2（均匀耦合→均匀距离）；g₁≡0 与 g₂(1,1)=1 的 spaceProj n 1 读数相同而 g₁≠g₂（投影非单射）；couplingFreq E₀=0,E₁=2,ħ=1 → 2（谱隙），timePhase t=1 → 2。',
 'REL-circle-method-closure': 'precisionError θ0 n = θ0/2^{n+1}：E_{n+1}=E_n/2，E_n>0 递减→0（NL-04/05）。',
 'INT-projection-loss-unified': '均匀二点 (1/2,1/2)：unifiedProjectionLoss=ln2 ∧ loss_info=0。',
 'INT-time-freq-dimension': 'ω_self=1, ω_ext=3, t=1 → unifiedRelativeTime=2；+g=5 仍 2；ω 同 → 0。',
 'INT-observation-theory': 'external=5, self₁=1, self₂=2 → unifiedObservation 都 =5，而 (5,1)≠(5,2)。',
 'INT-gr-sr-dec': 'R≠0,v≠0 ⇒ geodesicCurved≠a；dihedralSum≠2π ⇒ deficit≠0；平坦时曲率0/缺陷0/作用量0=SR。',
 'INT-number-coupling-contraction': 'n=2：2² 迭代 contractStep 2 次→1；precisionError θ0 (n+1)=θ0/2^{n+1}（割圆减半）。',
 'INT-thermo-info-entropy': 'β=0：gibbsEntropy=ln2；Bell 约化=ln2；H2(1/2,1/2)=ln2；k,T>0 ⇒ 0<kTln2。',
 'INT-three-sides': 'z2 见证 (true,true)、readR(0,0)=readR(0,1)、Lorentz 保 s²、∂²=0 同时成立。',
}
COUNTER = {
 'REJ-loss-entropy-general': '经典完全关联对：joint(t,t)=joint(f,f)=1/2，其余 0；边缘=1/2。则 joint_entropy=ln2，marginal_entropy=ln2，classical_info_loss=joint_entropy−marginal_entropy=0≠ln2。→ 一般无条件等式「投影损失=纠缠熵」被反例。Lean: BridgeLn2.loss_not_reading_entropy。',
 'U3-general-equation': '同 REJ-loss-entropy-general：经典完全关联对使 classical_info_loss=0 而 marginal_entropy=ln2；定义(B) 信息损失下一般无条件等式被反例（BridgeLn2.loss_not_reading_entropy，exit 0）。',
}
NON_REFUTABLE = {
 'REJ-proof-1plus1': '不是被反例推翻，而是写不出可证伪条件 → 不可证伪拒收（refutable=false 不适用；无 falsification.condition）。',
 'REJ-p-equals-np': '不是被反例推翻，而是写不出可证伪条件 → 不可证伪拒收。',
}

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    cards = {c['id']: c for c in crit['cards']}
    idx = json.load(open(os.path.join(HERE, 'lean_shape_index.json'), encoding='utf-8'))
    byname = {}
    for e in idx['entries']:
        byname.setdefault(e['name'], e)
    reason = json.load(open(os.path.join(HERE, 'reasoning.json'), encoding='utf-8'))
    chain_by_id = {c['id']: c for c in reason['chains']}
    allnames = set(byname.keys())
    cache = {}
    def lines_of(rel):
        if rel not in cache: cache[rel] = open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8').read().splitlines()
        return cache[rel]
    def proof_block(rel, line):
        ls = lines_of(rel); s = line - 1; j = s + 1
        while j < len(ls):
            l = ls[j]
            if l and not l[0].isspace() and not l.startswith('--') and not l.startswith('/-'):
                break
            j += 1
        return '\n'.join(ls[s:j]), (s + 1), j
    entries = []
    for c in data['contracts']:
        cid = c['id']; st = c['status']; card = cards.get(cid)
        am = {'assumptions': c.get('assumptions') or [], 'regime': c['scope']['regime'], 'domain': c['scope']['domain'], 'outside': c['scope']['outside'], 'lean': []}
        proofs = []
        gaps = []
        names = []
        if card:
            names = card['L']['theorem_names']
        for nm in names:
            e = byname.get(nm)
            if not e: gaps.append('shape index 缺 ' + nm); continue
            am['lean'].append({'theorem': nm, 'file': e['file'], 'line': e['line'], 'binders': e['binders'], 'hypotheses': e['hypotheses'], 'typeclasses': e['typeclasses'], 'model_tags': e['model_tags']})
            block, s, en = proof_block(e['file'], e['line'])
            tact = [t for t in TACTICS if re.search(r'\b' + t + r'\b', block)]
            ids = set(re.findall(r"[A-Za-z_\u03b1-\u03c9\u0391-\u03a9][A-Za-z0-9_']*", block))
            used = sorted((ids & allnames) - {nm})
            proofs.append({'theorem': nm, 'file': e['file'], 'start_line': s, 'end_line': en, 'tactics': tact, 'proof_style': ('tactic' if tact else 'term'), 'lemmas_used': used[:25], 'mathlib_hits': e.get('mathlib_hits', [])})
        derivation = {'type': 'lean_proof' if proofs else ('reasoning_chain' if cid in chain_by_id else 'none'), 'proofs': proofs}
        if cid in chain_by_id:
            derivation['chain_steps'] = [{'step': s['step'], 'label': s['label'], 'text': s.get('text', '')[:160]} for s in chain_by_id[cid]['steps']]
        pe = POSITIVE.get(cid)
        ce = COUNTER.get(cid)
        nr = NON_REFUTABLE.get(cid)
        if st == 'proven' and not pe: gaps.append('positive_example 未收录（curated 未写）')
        if st == 'falsified' and not (ce or nr): gaps.append('counterexample 未收录')
        expl = None
        if st == 'proven':
            parts = []
            for p in proofs:
                tact = ','.join(p.get('tactics') or []) or '(term proof)'
                parts.append('%s [%s] tactics[%s]' % (p['theorem'], p.get('proof_style'), tact))
            expl = '推导参考：' + (c['theorem_annotation'].get('statement') or c['claim'])[:180] + '。形式化参考：' + '；'.join(parts)[:360] + '；详见 derivation_records.json#' + cid
        if st == 'falsified':
            expl = nr if nr else ('证伪说明：' + (ce or c['falsification'].get('condition', ''))[:260])
        entry = {'id': cid, 'kind': c['kind'], 'status': st, 'claim': c['claim'],
                 'assumption_model': am, 'derivation': derivation,
                 'proof_explanation': expl if st == 'proven' else None,
                 'refutation_explanation': expl if st == 'falsified' else None,
                 'positive_example': ({'text': pe, 'source': 'curated'} if pe else None),
                 'counterexample': ({'text': ce, 'lean': 'BridgeLn2.lean:loss_not_reading_entropy', 'source': 'curated-from-BridgeLn2'} if ce else None),
                 'boundary': c['scope'].get('outside', ''),
                 'blocker': {'kind': c['blocker']['kind'], 'detail': c['blocker']['detail'], 'discharge_path': c['blocker']['discharge_path']},
                 'gaps': gaps}
        entries.append(entry)
    out = {'schema': 'EXPLAIN/1', 'date': '2026-12-18',
           'note': '解释层：每条契约的假设模型（scope+assumptions+Lean binders/hypotheses/typeclasses）+ 推导（proof block 的 tactic/引理）+ 正例（curated）/反例（curated 反例引用 Lean loss_not_reading_entropy）+ 分界 + 缺口。',
           'counts': {'entries': len(entries),
                      'proven_with_proof': sum(1 for e in entries if e['status'] == 'proven' and e['derivation']['proofs']),
                      'with_positive_example': sum(1 for e in entries if e['positive_example']),
                      'with_counterexample': sum(1 for e in entries if e['counterexample']),
                      'with_nonrefutable_note': sum(1 for e in entries if e['refutation_explanation'] and '不可证伪' in e['refutation_explanation']),
                      'entries_with_gaps': sum(1 for e in entries if e['gaps'])},
           'entries': entries}
    with open(os.path.join(HERE, 'explanations.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('explanations entries=%d | proven_with_proof=%d | with_positive_example=%d | with_counterexample=%d | gaps_entries=%d' % (out['counts']['entries'], out['counts']['proven_with_proof'], out['counts']['with_positive_example'], out['counts']['with_counterexample'], out['counts']['entries_with_gaps']))
    g = [(e['id'], e['gaps']) for e in entries if e['gaps']]
    for x in g[:20]: print('  GAP', x)
    return 0

if __name__ == '__main__':
    sys.exit(main())
