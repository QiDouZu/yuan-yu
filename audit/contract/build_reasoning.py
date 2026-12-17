#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_reasoning.py — L2 推理谱系层（REASONING/1）

把七条 INT-* 整合链的「分层推理」做成机读记录：
  1 references       子模型参考依据（= 契约 parents）
  2 shared_structure 共享结构（= assumptions 里的「共享结构」条 + 统一对象）
  3 layered_conclusion 分层结论（= theorem_annotation.statement + claim + Lean 联合定理坐标）
  4 falsification_boundary 证伪分界（= falsification.condition + scope.outside + blocker）

并挂上 coupling_refs（现有耦合边）。输出 audit/contract/reasoning.json。
只读派生：不改任何 status；六条未登记的链 coupling_edges=[] 且 coupling_status="not_registered"。
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'reasoning.json')
DATE = '2026-12-18'

# 人工整理的「统一结构 / 分层结论（人读一句话）」，其余字段直接从 contracts 取
CURATED = {
 'INT-projection-loss-unified': {
   'short': '投影损失统一链',
   'shared': '投影丢信息 → 读数熵增（统一读数熵 unifiedProjectionLoss；均匀二点实例）',
   'conclusion_human': '各子模型实例统一为读数熵 = ln2（S5 最大熵 / 纠缠熵 / 退相干）',
   'boundary_human': '≠ 经典信息损失 0（loss_info 在完全关联时=0）'},
 'INT-time-freq-dimension': {
   'short': '时间/频率/维度统一链',
   'shared': '耦合频率差 → 相对时间（unifiedRelativeTime = Δω·t = 相位差）',
   'conclusion_human': '相对时间 Δω·t，规范平移不变，同频零漂移 → 绝对频率/绝对时间不可读',
   'boundary_human': '规范不变量（绝对频率不可读）≠ 绝对时间'},
 'INT-observation-theory': {
   'short': '观察论统一链',
   'shared': '观测 = 投影丢自身项（unifiedObservation；读数=外部）',
   'conclusion_human': '读数捕获外部（丢自身）→ 非单射一类不可恢复 ∧ 错认=外部当自身',
   'boundary_human': '捕获外部 ≠ 恢复自身'},
 'INT-gr-sr-dec': {
   'short': 'GR/SR/DEC 统一链',
   'shared': '曲率 = 离散缺陷 = 单纯复形（平坦零点共存：曲率0/缺陷0/Regge作用量0）',
   'conclusion_human': '平坦极限 = SR；曲率非零 = 缺陷非零',
   'boundary_human': '全等价 GR=DEC（Regge 连续极限→EFE）待验，是猜想不是已证'},
 'INT-number-coupling-contraction': {
   'short': '数论/耦合/收缩统一链',
   'shared': '正向切生维度（1→2→2ⁿ）+ 反向收缩回 1（contractStep/collatzStep）',
   'conclusion_human': '1 是吸引子；2ⁿ→1、1→4→2→1、奇数 3/5/7→1、割圆减半',
   'boundary_human': '一般任意态→1 = Collatz 猜想（数学未证），只证特例'},
 'INT-thermo-info-entropy': {
   'short': '热力学/信息/熵统一链',
   'shared': '熵泛函 H=−Σp ln p 连接信息—能量—温度（Gibbs β=0 / Bell 约化 / Landauer）',
   'conclusion_human': '熵统一 ln2（Gibbs β=0 / Bell 约化 / 最大混合）+ Q≥kBTln2 + 正性',
   'boundary_human': '等温/平衡假设不可去；非平衡/非广延待'},
 'INT-three-sides': {
   'short': '三侧面统一链',
   'shared': 'QM/DEC/相对论共享具体子结构：Z2 / 投影非单射 / 群作用（+∂²=0、Lorentz 保 s²）',
   'conclusion_human': '三侧面具体共享点成立；全同构 G7 未证、不声称',
   'boundary_human': '全同构 G7（保运算映射双向互译）开放'},
}

def main():
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    crit = json.load(open(os.path.join(HERE, 'criteria.json'), encoding='utf-8'))
    cards = {c['id']: c for c in crit['cards']}
    chains = []
    for cid, cur in CURATED.items():
        c = next(x for x in data['contracts'] if x['id'] == cid)
        card = cards.get(cid)
        shared_assumptions = [a for a in c['assumptions'] if '共享' in a]
        steps = [
            {'step': 1, 'kind': 'references', 'label': '参考依据（子模型已证，各自独立成立）',
             'contracts': list(c.get('parents') or []),
             'text': '子模型参考依据：' + ', '.join(c.get('parents') or [])},
            {'step': 2, 'kind': 'shared_structure', 'label': '共享结构（耦合点）',
             'text': cur['shared'],
             'from_assumptions': shared_assumptions},
            {'step': 3, 'kind': 'layered_conclusion', 'label': '分层结论（联合定理）',
             'text': cur['conclusion_human'],
             'formal_statement': c['theorem_annotation'].get('statement',''),
             'lean': {'file': c['theorem_annotation'].get('lean_file'), 'exit': c['theorem_annotation'].get('lean_exit'),
                      'theorem_names': (card['L']['theorem_names'] if card else [])}},
            {'step': 4, 'kind': 'falsification_boundary', 'label': '证伪分界',
             'text': cur['boundary_human'],
             'falsification_condition': c['falsification'].get('condition'),
             'outside_scope': c['scope'].get('outside'),
             'blocker': {'kind': c['blocker']['kind'], 'detail': c['blocker']['detail']}},
        ]
        chains.append({'id': cid, 'short': cur['short'], 'status': c['status'],
                       'steps': steps,
                       'coupling_edges': list(c.get('coupling_refs') or []),
                       'coupling_status': 'registered' if c.get('coupling_refs') else 'not_registered'})
    out = {'schema': 'REASONING/1', 'date': DATE,
           'note': 'L2 推理谱系：七条 INT 链的 参考→共享结构→分层结论→证伪分界 四步机读记录 + Lean 联合定理坐标 + coupling_refs；只读派生不改状态。',
           'counts': {'chains': len(chains), 'with_coupling_edges': sum(1 for x in chains if x['coupling_edges'])},
           'chains': chains}
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('chains=%d with_coupling_edges=%d' % (len(chains), out['counts']['with_coupling_edges']))
    for ch in chains:
        print(' ', ch['id'], '| steps', len(ch['steps']), '| coupling', ch['coupling_status'], len(ch['coupling_edges']))
    return 0

if __name__ == '__main__':
    sys.exit(main())
