#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_authority_forms.py — 权威的推导记录四段式（AUTHORITY_FORMS/1）

阿余口径（2026-12-18）：权威也按「命题 P / 假设 H / 规则 R / 结论 C」表述，作为**高价值参考**。
来源：authority_registry.json（30 条，19 条 SOURCES 表 + 11 条补）。
本文件把每条权威整理成四段式：
  P 命题：原文声称什么（带坐标）；
  H 假设：原文自己的模型/公理/条件（curated 的权威有，未抽的标 not_extracted_from_original）；
  R 规则：原文是一手证明 / 综述转述 / 实验数据 / conjecture（用 registry.level 与 coords 里的性质词）；
  C 结论 + 边界；外推到元语模型的落差（reference 用途，不是证明）。
诚实：H/边界 多数只到 coords 级，未逐字回读原文；带 curated_H 的是从既有 SOURCES 记录与 META §7 的摘要。不编造。
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

# curated 高价值条目的 H（原文自己的假设，来自 SOURCES coords / META §7 的内容）
CURATED = {
 'AUTH-01': {'H': ['惯性系（狭义相对论公设）', '光速不变', '接收器瞬时速度局部读数'], 'boundary': '惯性系/平直时空；rapidity 是现代表示；非 Unruh 温度', 'nature': '一手理论推导'},
 'AUTH-02': {'H': ['Lorentz 流形', 'Levi-Civita 连接', '爱因斯坦等效原理 EEP（locality，局部惯性系）'], 'boundary': '局部；EEP→弯曲是 plausibility 非 prove；GR 全等价 GR=DEC 待验', 'nature': '讲义（权威综述）'},
 'AUTH-03': {'H': ['单色光', '单电子全吸收（§8 附加假设）', '逸出功 W'], 'boundary': '单光子单电子极限；多光子/能带需修', 'nature': '一手理论'},
 'AUTH-08': {'H': ['弱耦合近全同极限环', '相位约化', '全连接正弦耦合', '有限 N'], 'boundary': 'N→∞ 自洽/Kc/稳定性未证；不等于自由线性相位同频（两层）', 'nature': '综述转述 Kuramoto'},
 'AUTH-09': {'H': ['热库 T', '逻辑不可逆擦除', '等温过程（额外假设）'], 'boundary': 'ΔS_env≥k ln2 是 Bennett 熵补偿；Q≥kBTln2 未由综述逐式证明；非平衡/可逆绕过', 'nature': '综述+argued'},
 'AUTH-10': {'H': ['平衡态', '约束变分（MaxEnt）', '固定 β=1/kT'], 'boundary': '平衡/MaxEnt 内；§5 温度需热库定义', 'nature': 'proposed reinterpretation'},
 'AUTH-11': {'H': ['QFT on Minkowski', '匀加速 Rindler 楔', 'Bogoliubov 变换'], 'boundary': 'QFT derived；不依赖 detector；1976 原文未抓；我们只做运动学 toy', 'nature': '综述（derived result）'},
 'AUTH-15': {'H': ['量子公设（密度矩阵 Trρ=1）', '偏迹定义', '底 2：1 bit；自然对数 ln2'], 'boundary': '§2.4.3 Bell 约化 I/2 是外部输入；底 2 与自然对数要换算', 'nature': '教材'},
 'AUTH-16': {'H': ['AdS/CFT 全息', '半经典', '广义纠缠熵（MVEH 等）'], 'boundary': 'proposed+argued，非一般 QFT 定理；§II AdS3/CFT2 精确，§III ~3/2 非精确', 'nature': 'proposal（非已证）'},
 'AUTH-17': {'H': ['AdS/CFT 全息', '热场双态已有解'], 'boundary': 'suggest/conjecture/speculate；§6 自认 not claim to prove', 'nature': 'conjecture（非已证）'},
 'AUTH-18': {'H': ['半经典', '局部 Rindler 视界', '共形一阶驻值'], 'boundary': 'hypothesis+conditional；§IV Eq.21 非共形 conjecture-and-assume', 'nature': 'hypothesis（条件）'},
 'AUTH-21': {'H': ['离散随机变量', 'Shannon 熵'], 'boundary': 'DPI 是互信息非熵单调；H(marginal)≤H(joint)', 'nature': '教材'},
 'AUTH-22': {'H': ['纯态', '二分系统', '偏迹'], 'boundary': 'Eq.5.216 纯态纠缠熵 E=S(ρ_A)；一般混合态不同', 'nature': '讲义'},
 'AUTH-23': {'H': ['局部短波列', '瞬时共动惯性系等价（locality）'], 'boundary': '只在 v(t) 变化可忽略的时段成立', 'nature': '综述（locality 假设+界限）'},
 'AUTH-27': {'H': ['源惯性', '加速接收器', '短波列极限'], 'boundary': '§4 Eq.16 瞬时读数；非任意长时加速', 'nature': '理论推导'},
 'AUTH-24': {'H': ['Regge 离散化（单纯复形）', '曲率=缺陷角'], 'boundary': '离散 toy；连续极限→EFE 未证；全等价 GR=DEC 待验', 'nature': '综述+原始'},
 'AUTH-04': {'H': ['单色光照射金属', '单电子逸出（光电子）', '遏止电压关系 ½mv²=Ve'], 'boundary': 'OCR 指数损坏，只取可读数字；p.374 Na 偏离<.01V；p.390 h 精度~0.5%', 'nature': '实验'},
 'AUTH-05': {'H': ['弱相互作用中的 θ-τ 谜', '极化核取向', '赝标量 p·σ'], 'boundary': 'p.254-255；是提问+suggested experiments，非证明', 'nature': '提问+实验建议'},
 'AUTH-06': {'H': ['极化 Co60 的 β 衰变', '低温极化核', 'β 不对称 α<0'], 'boundary': 'p.1413-1414；未测引力 P', 'nature': '实验'},
 'AUTH-07': {'H': ['弱相互作用 V−A 理论（后续理论化）'], 'boundary': 'V−A 是 F-G 1958 后续，不是 Lee-Yang/Wu 原文结论', 'nature': '后续理论'},
 'AUTH-12': {'H': ['定域隐变量理论', '测量设置独立（locality）'], 'boundary': 'proved 条件性 no-go；Eq.15；原文无 CHSH', 'nature': '一手理论（条件性）'},
 'AUTH-13': {'H': ['定域隐变量', '两个二分测量', '|S|≤2'], 'boundary': 'PRL 23,880：Proposed Experiment...（实验提案）；S 上界经 Horodecki 综述给出', 'nature': '实验提案'},
 'AUTH-14': {'H': ['二分量子态', 'CHSH 关联'], 'boundary': '§IV.A Eq.15-18 Tsirelson 2√2；§V.A Eq.28 S=−Trρlogρ', 'nature': '综述'},
 'AUTH-19': {'H': ['Lorentz 不变性综述', 'terrestrial + astrophysical 观测约束'], 'boundary': '具体实验原文未逐篇抓；是综述转引', 'nature': '综述'},
 'AUTH-20': {'H': ['Hilbert 空间', '闭凸集', '完备性'], 'boundary': 'Projection Theorem p.5/p.6；非完备/非闭/非凸不适用', 'nature': '教材'},
 'AUTH-25': {'H': ['Hilbert 闭子空间', '最小化序列+平行四边形律', '完备性'], 'boundary': 'p.4 Thm.11；证明 pp.15-16', 'nature': '讲义'},
 'AUTH-26': {'H': ['L²(Ω,G,P)', '条件期望=正交投影'], 'boundary': 'p.1 Def.1；塔性质 p.2；L¹ 条件期望不能由正交投影定义', 'nature': '讲义'},
 'AUTH-28': {'H': ['Lorentz 流形 GR 教材（原文未抓）'], 'boundary': '无 URL，仅引用中提及；未抓原文', 'nature': '教材（未抓）'},
 'AUTH-29': {'H': ['超平面排列 / Weyl chambers'], 'boundary': '无 URL，仅引用中提及；未抓原文', 'nature': '教材（未抓）'},
 'AUTH-30': {'H': ['割圆术：圆内接/外切正多边形逼近'], 'boundary': '无 URL，仅引用中提及；未抓原文', 'nature': '古典方法（未抓）'},
}

def main():
    ar = json.load(open(os.path.join(HERE, 'authority_registry.json'), encoding='utf-8'))
    entries = []
    for e in ar['entries']:
        cur = CURATED.get(e['id'], {})
        lev = e.get('level', '')
        nature = cur.get('nature', ('conjecture/proposal' if any(k in lev for k in ['提案']) else '参见 coords'))
        # 性质从 level/coords 文本推断
        if 'nature' not in cur:
            txt = (e.get('level','') + ' ' + e.get('coords',''))
            if 'proposed' in txt or '提案' in txt: nature = 'proposal/conjecture（非已证）'
            elif 'conjecture' in txt or 'proposed' in txt: nature = 'conjecture（非已证）'
            elif '一手' in nature: pass
        forms = {
            'id': e['id'], 'name': e['name'],
            'P': {'claim_area': e.get('coords', ''), 'note': '原文声称（coords 级；未逐字回读原文）'},
            'H': {'assumptions': cur.get('H', []), 'H_status': 'curated_from_coords' if cur.get('H') else 'not_extracted_from_original'},
            'R': {'nature': nature, 'verification_level': lev, 'urls': e.get('urls', [])},
            'C': {'summary': e.get('coords', '')[:200], 'boundary': cur.get('boundary', '见 coords；未逐字回读原文')},
            'url_status': e.get('url_status'), 'original_sha256': e.get('original_sha256'),
            'sha256_status': e.get('sha256_status'),
            'reference_value': 'high-value reference（不是证明、不是门槛）',
        }
        entries.append(forms)
    out = {'schema': 'AUTHORITY_FORMS/1', 'date': '2026-12-18',
           'note': '权威的推导记录四段式（P/H/R/C）作为高价值参考。H curated 的来自 SOURCES coords / META §7；未抽的标 not_extracted_from_original（不编造）。原文未在本地，original_sha256=null。',
           'count': len(entries), 'with_curated_H': sum(1 for x in entries if x['H']['H_status'] == 'curated_from_coords'),
           'entries': entries}
    with open(os.path.join(HERE, 'authority_forms.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    print('authority_forms=%d with_curated_H=%d' % (len(entries), out['with_curated_H']))
    return 0

if __name__ == '__main__':
    sys.exit(main())
