#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_references.py — 层 R：引用记录（REFERENCES/1）

把 contracts.json 里的 evidence[] 自由文本拆成类型化引用记录，并尽量把其中的
"<File>.lean:<name>/<name>..." 逐个解析到 Lean 声明（file:line:decl_kind）。

输出： audit/contract/references.json
  refs[]           每条 evidence = 一个 ref：{ref_id, contract, idx, text, kinds[], primary, role, atoms[], unresolved_tokens[]}
  lean_atoms[]      所有解析成功的 Lean 声明：{ref_id, name, file, line, decl_kind}
  totals           统计

kind 词表（多标签 kinds 保留字符串里的全部线索；primary 按优先级取一个）：
  lean_local            有 .lean: 的本地 Lean 声明引用（theorem/lemma/def/...）
  lean_module           只写模块/文件名的本地 Lean 引用（BridgeLn2、NcellHomology…）
  mathlib               Mathlib 定理/记号（Mathlib ...、Real.sin_lt…）
  authority             外部权威教材/论文（Arnold、Carroll、N&C、Jaynes、Einstein…）
  external_conjecture   外部未证猜想/提案（RT、ER=EPR、Jacobson、未证 Collatz）
  internal_hypothesis   阿余假设/猜想/口径（阿余…、unified_caliber H1、AGENTS 口径）
  audit_record          审计/撤回/开放记录（RECHECK、retracted、G7/G8 开放、README:56）
  internal_derivation   内部研究推导文档（DERIVATION、thread、CAUSAL、总账、MR*、子代理卡…）
约束：纯标注派生，不改 contracts.json；分类为启发式，主类按优先级落一个，kinds 里保留复数线索。
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'references.json')
DATE = '2026-12-18'

KIND_VOCAB = ['lean_local','lean_module','mathlib','authority','external_conjecture','internal_hypothesis','audit_record','internal_derivation']

AUTH_RE = re.compile(r'(Strogatz|Arnold|Jaynes|Cover[-–]?Thomas|N&C|Preskill|Einstein|Carroll|Mattingly|Bennett|Crispino|Mashhoon|Wald|MTW|Bourbaki|Orlik[- ]?Terao|Archimedes|Regge|Lee[-–]?Yang|Wu 1957|F-G 1958|Millikan|Dirac|Weyl)')
CONJ_RE = re.compile(r'(RT proposed|提案|自认不证明|ER=EPR|Jacobson|Collatz 猜想数学未证|RT/Jacobson 条件性|RT hep-th|ER=EPR 1306|Jacobson 1505|RT[：:]|RT\b)')
HYP_RE = re.compile(r'(阿余|unified_caliber H1|AGENTS 口径)')
AUDIT_RE = re.compile(r'(RECHECK|retracted|G7 三侧面同构开放|G8 开放|README:56)')
RES_RE = re.compile(r'(DERIVATION|thread|CAUSAL|PROOF_ROUTE|总账|MR\d|SAME_ASSUMPTIONS_BRIDGE|NL-0?\d|子代理卡|number_theory_discrete|数论原理|META §|README:56|子模型|BridgeLn2 边界|BridgeLn2 反例|BridgeObserver|unified_caliber|BRIDGE_三缺项|HYP-general-to-special)')
MATHLIB_RE = re.compile(r'(Mathlib|Real\.(?:sin_lt|sin_le|abs_sub_sin_le|exp_pos|log_pos|cosh_sub_sinh)|sin_ge_sub_cube)')
LEAN_MODULE_RE = re.compile(r'(NcellHomology|CouplingLift|Projection\.|ProjectionLoss|V4_RelativeFrequency|MutualReference\d*)')


def load(path):
    with open(path, encoding='utf-8') as f: return json.load(f)


def decl_index():
    """{filename: {name: (line, kind)}} 扫三个目录的 .lean 声明。"""
    idx = {}
    for sub in ('bridge_20261218', 'lean_audit', 'transparent_student'):
        d = os.path.join(ROOT, sub)
        if not os.path.isdir(d): continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.lean'): continue
            lines = open(os.path.join(d, fn), encoding='utf-8').read().splitlines()
            m = {}
            for i, l in enumerate(lines):
                mm = re.match(r"^\s*(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|structure|abbrev|inductive|class|instance)\s+([A-Za-z_][A-Za-z0-9_'.]*)", l)
                if mm:
                    nm = mm.group(2)
                    if nm not in m: m[nm] = (i + 1, mm.group(1))
            idx[fn] = m
    return idx


def classify(text):
    ks = []
    if re.search(r'[A-Za-z0-9_]+\.lean:', text): ks.append('lean_local')
    if MATHLIB_RE.search(text): ks.append('mathlib')
    if LEAN_MODULE_RE.search(text): ks.append('lean_module')
    if AUTH_RE.search(text): ks.append('authority')
    if CONJ_RE.search(text): ks.append('external_conjecture')
    if HYP_RE.search(text): ks.append('internal_hypothesis')
    if AUDIT_RE.search(text): ks.append('audit_record')
    if RES_RE.search(text): ks.append('internal_derivation')
    return ks


# 22 个未解析缩写 token → 真实声明名（按 ref_id 上下文一一对应；2026-12-18 L1 后清理）
ALIASES = {
  ('EXT-kuramoto#3', 'locking_condition'): 'kuramoto_locking_condition',
  ('EXT-kuramoto#3', 'locking_necessary'): 'kuramoto_locking_necessary',
  ('EXT-kuramoto#3', 'verified'): 'kuramoto_verified',
  ('EXT-landauer-jaynes#4', 'bound'): 'landauer_bound',
  ('EXT-landauer-jaynes#4', 'bound_positive'): 'landauer_bound_positive',
  ('EXT-landauer-jaynes#4', 'verified'): 'landauer_verified',
  ('EXT-bell-vn#4', 'offdiag'): 'bellRhoA_offdiag',
  ('EXT-bell-vn#4', 'is_half_I'): 'bellRhoA_is_half_I',
  ('REL-circle-method-closure#1', 'halving'): 'precisionError_halving',
  ('REL-circle-method-closure#1', 'approaches_but_never_zero'): 'precisionError_approaches_but_never_zero',
  ('REL-circle-method-closure#4', 'precisionError_explicit'): 'precisionError',
  ('REL-circle-method-closure#7', 'nonneg'): 'perimeterDeficit_nonneg',
  ('REL-circle-method-closure#7', 'cubic_bound'): 'perimeterDeficit_cubic_bound',
  ('REL-circle-method-closure#7', 'ratio_upper'): 'perimeterDeficit_ratio_upper',
  ('INT-time-freq-dimension#1', 'gauge'): 'unify_relative_time_gauge',
  ('INT-time-freq-dimension#1', 'same_freq_zero'): 'unify_same_freq_zero_time',
  ('INT-observation-theory#1', 'noninjective'): 'unify_observation_noninjective',
  ('INT-observation-theory#1', 'misrecognition'): 'unify_misrecognition',
  ('INT-gr-sr-dec#1', 'deficit'): 'unify_flat_zero_deficit',
  ('INT-gr-sr-dec#1', 'action'): 'unify_flat_zero_action',
  ('INT-three-sides#1', 'z2'): 'unify_three_sides_z2',
  ('INT-three-sides#1', 'group'): 'unify_three_sides_group',
}

def atoms_for(text, idx, ref_id=None):
    """抽取 '<File>.lean:<names...>' 里面的名字；返回 (atoms, unresolved)。"""
    atoms = []; unresolved = []
    for m in re.finditer(r'([A-Za-z0-9_]+)\.lean:([^（(；;\n]+)', text):
        fn = m.group(1) + '.lean'
        rest = m.group(2)
        # 截到第一个空白（后面的中文备注）
        rest = re.split(r'\s', rest.strip())[0]
        for tok in [t.strip() for t in rest.split('/') if t.strip()]:
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_']*$", tok):
                unresolved.append(tok); continue
            hit = idx.get(fn, {}).get(tok)
            if hit:
                atoms.append({'name': tok, 'file': fn, 'line': hit[0], 'decl_kind': hit[1]})
            elif ref_id is not None and (ref_id, tok) in ALIASES:
                real = ALIASES[(ref_id, tok)]
                h2 = idx.get(fn, {}).get(real)
                if h2:
                    atoms.append({'name': real, 'file': fn, 'line': h2[0], 'decl_kind': h2[1], 'aliased_from': tok})
                else:
                    unresolved.append(tok + ' (alias -> ' + real + ' 也未找到)')
            else:
                unresolved.append(tok)
    return atoms, unresolved


def main():
    data = load(os.path.join(HERE, 'contracts.json'))
    idx = decl_index()
    refs = []; all_atoms = []
    for c in data['contracts']:
        for i, text in enumerate(c.get('evidence') or []):
            ks = classify(text)
            if not ks: ks = ['internal_derivation']   # 兜底并会在 validator 里单独标 fallback
            primary = next(k for k in ['lean_local','mathlib','external_conjecture','internal_hypothesis','audit_record','authority','lean_module','internal_derivation'] if k in ks)
            atoms, unresolved = atoms_for(text, idx, '%s#%d' % (c['id'], i))
            ref = {'ref_id': '%s#%d' % (c['id'], i), 'contract': c['id'], 'idx': i, 'text': text,
                   'kinds': ks, 'primary': primary, 'role': 'support',
                   'atoms': atoms, 'unresolved_tokens': unresolved,
                   'conditions_from_contract': {'assumptions': c.get('assumptions') or [], 'scope_regime': c['scope']['regime'], 'scope_domain': c['scope']['domain']}}
            refs.append(ref)
            for a in atoms:
                aa = dict(a); aa['ref_id'] = ref['ref_id']; aa['contract'] = c['id']; aa['contract_status'] = c['status']; all_atoms.append(aa)
    from collections import Counter
    totals = {'evidence_strings': len(refs), 'contracts': len(data['contracts']),
              'by_primary': dict(Counter(r['primary'] for r in refs)),
              'by_kind_any': {}, 'atoms_resolved': len(all_atoms),
              'atoms_by_decl_kind': dict(Counter(a['decl_kind'] for a in all_atoms)),
              'unresolved_tokens': sum(len(r['unresolved_tokens']) for r in refs),
              'aliased_atoms': sum(1 for a in all_atoms if a.get('aliased_from')),
              'atoms_in_proven_contracts': sum(1 for a in all_atoms if a['contract_status'] == 'proven')}
    for k in KIND_VOCAB:
        totals['by_kind_any'][k] = sum(1 for r in refs if k in r['kinds'])
    out = {'schema': 'REFERENCES/1', 'date': DATE,
           'note': '层 R 引用记录：evidence 自由文本 → 类型化引用 + Lean 声明原子。启发式分类（primary 按优先级取一，kinds 保留复数线索）；缩写 token 按 ALIASES 上下文映射（atom.aliased_from 记录原名）；仍未解析的原样保留；条件取契约级 assumptions+scope（对外部权威原文条件不自动成立）。不改 contracts.json。',
           'kind_vocab': KIND_VOCAB, 'totals': totals, 'refs': refs, 'lean_atoms': all_atoms}
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('refs=%d primary=%s' % (len(refs), totals['by_primary']))
    print('atoms_resolved=%d by_decl=%s unresolved_tokens=%d atoms_in_proven=%d' % (totals['atoms_resolved'], totals['atoms_by_decl_kind'], totals['unresolved_tokens'], totals['atoms_in_proven_contracts']))
    print('by_kind_any:', totals['by_kind_any'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
