# -*- coding: utf-8 -*-
"""twin_ab_spectrum — 孪生脑对话/解析层真实 held-out A-B：Balmer 谱线波长预测。

A(孪生脑底层换算)=只用 Hα 标定 R∞，δE=1/4−1/n²，预测 Hβ/Hγ/Hδ 波长。
B(基线)=拿 Hα 波长当所有线预测(最简基线)。
真实谱线(NIST 真空波长,L2 外部挂点,落在浮点区间):Hα656.28/Hβ486.13/Hγ434.05/Hδ410.17 nm。
判据:外部真实谱线作 held-out 对齐;孪生脑=外部 Rydberg 结构的一个解(TRANSLATOR/1 observation_to_base)。
"""
from fractions import Fraction as F
import json

# 真实 Balmer 真空波长(nm)——L2 挂点,不做判据只作对齐
REAL = {'Ha': (656.28, 3), 'Hb': (486.13, 4), 'Hg': (434.05, 5), 'Hd': (410.17, 6)}

# 只用 Hα 标定 R∞:  λ_Hα = c/(R∞·(1/4−1/9)) = c/(R∞·5/36)
# 用 Hα 真实波长反推 c/R∞ 的乘积,再预测其余
lam_Ha = REAL['Ha'][0] * 1e-9          # m
delta_Ha = F(1, 4) - F(1, 9)          # 5/36
const = lam_Ha * float(delta_Ha)       # = c/R∞ 的实测标定(m)

def predict_A(n):
    delta = F(1, 4) - F(1, n*n)
    return const / float(delta) * 1e9   # nm

def predict_B(n):
    return REAL['Ha'][0]                 # 基线:全部猜 Hα

rows = []
for name, (real_nm, n) in REAL.items():
    if name == 'Ha': continue            # Hα 是训练(标定),不进 held-out
    a = predict_A(n); b = predict_B(n)
    rows.append({'line': name, 'real_nm': real_nm, 'A_nm': round(a, 3), 'B_nm': round(b, 3),
                 'A_err_nm': round(abs(a - real_nm), 3), 'B_err_nm': round(abs(b - real_nm), 3)})

mse_A = sum(r['A_err_nm']**2 for r in rows) / len(rows)
mse_B = sum(r['B_err_nm']**2 for r in rows) / len(rows)
benefit = mse_A < mse_B
print(json.dumps({'heldout_lines': rows, 'mse_A_nm2': round(mse_A, 3),
                  'mse_B_nm2': round(mse_B, 3), 'benefit': bool(benefit),
                  'note': 'A=底层换算(仅Hα标定R∞), B=基线(全猜Hα); 判据=外部NIST谱线对齐'},
                 ensure_ascii=False, sort_keys=True))
