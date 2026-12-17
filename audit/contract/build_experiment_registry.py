#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_experiment_registry.py — L4 experiment 面：把 audit/nl_test_numeric.json 的 9 条数值测试登记为实验面

- 输出 audit/contract/experiment_registry.json（EXPERIMENT/1），每条记 claim/method/verdict/contract_refs/artifact/source_sha256/is_proof=false。
- 把 experiment 面（kind=experiment, status=available, artifact=audit/nl_test_numeric.json#NL-xx）挂到 contracts.json 的对应契约 faces（幂等）。
诚实边界：这些是数值/穷举测试，不是 Lean 证明；只检验量词、常数与边界。is_proof=false。
"""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NL = os.path.join(ROOT, 'audit', 'nl_test_numeric.json')
MAP = {
 'NL-01': (['S1-phase'], '同频谱/相位差——相位差恒定⟺ω₁=ω₂ 的数值核对；异频到达 π 的时刻'),
 'NL-02': (['S1-phase'], '和角公式 sin(kx−ωt)=sin(kx)cosωt−cos(kx)sinωt 的数值核对'),
 'NL-03': (['YU-cut-orthant'], 'n 轴 2ⁿ 卦限两两不交+坐标全非零覆盖；坐标零点不属任何开卦限（a.e. 覆盖）'),
 'NL-04': (['YU-lossy-approx','REL-circle-method-closure'], '弦<弧；单弦差→1/8、周长/面积亏→1/4，与 E_n 的 1/2 分开'),
 'NL-05': (['REL-circle-method-closure'], 'Σ(1/2)^(n+1)=1−2^-N 有理精确'),
 'NL-06': (['S5-entropy-max','R-ln2-bridge'], '二点均匀熵=ln2；误差减半=ln2；但「几何级数=纠缠熵」仍需定义映射'),
 'NL-07': (['EXT-lorentz'], 'Lorentz boost 保 s²=t²−x² 数值核对（Mathlib cosh²−sinh²=1）'),
 'NL-08': (['EXT-lorentz'], '速度合成 tanh 相加的数值核对'),
 'NL-09': (['HYP-general-to-special'], 'Collatz n=1..10000 有限样本全到 1；不能推出对所有 n 成立'),
}

def main():
    raw = open(NL, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    nl = json.loads(raw.decode('utf-8'))
    data = json.load(open(os.path.join(HERE, 'contracts.json'), encoding='utf-8'))
    byid = {c['id']: c for c in data['contracts']}
    entries = []
    for r in nl['results']:
        tid = r['test']
        refs, note = MAP.get(tid, ([], ''))
        entries.append({'id': tid, 'claim': r.get('claim', ''), 'method': r.get('method', ''), 'verdict': r.get('verdict', ''),
                        'contract_refs': refs, 'note': note, 'artifact': 'audit/nl_test_numeric.json#' + tid,
                        'source_sha256': sha, 'kind': 'numeric_test', 'is_proof': False})
        for cid in refs:
            c = byid.get(cid)
            if c is None: continue
            faces = c.setdefault('faces', [])
            art = 'audit/nl_test_numeric.json#' + tid
            if not any(f.get('kind') == 'experiment' and f.get('artifact') == art for f in faces):
                faces.append({'kind': 'experiment', 'status': 'available', 'artifact': art, 'exit': None, 'completable': False, 'completion_path': ''})
    out = {'schema': 'EXPERIMENT/1', 'date': '2026-12-18',
           'note': 'L4 experiment 面：audit/nl_test_numeric.json 的 9 条数值/穷举测试登记；is_proof=false（只检验量词/常数/边界，不作证明）。',
           'source': 'audit/nl_test_numeric.json', 'source_sha256': sha, 'count': len(entries), 'entries': entries}
    with open(os.path.join(HERE, 'experiment_registry.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(HERE, 'contracts.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1); f.write('\n')
    nf = sum(1 for c in data['contracts'] if any(f.get('kind') == 'experiment' for f in c.get('faces', [])))
    print('experiment entries=%d; contracts with experiment face=%d' % (len(entries), nf))
    return 0

if __name__ == '__main__':
    sys.exit(main())
