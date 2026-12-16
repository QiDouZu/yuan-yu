# -*- coding: utf-8 -*-
"""couple_lift_n — 耦合接入一般化：N 个参照物投影到均值丢 N−1 相对差，耦合补全。

回应阿余：多变量=多参照物。投影=均值(丢 N−1 相对)，耦合=加 N−1 相对差轴(唯一重建)。
"""
from fractions import Fraction as F

def proj(y): return sum(y) / len(y)                    # 投影 π=均值（丢 N−1 相对）
def rel(y):
    m = proj(y)
    return [y[i] - m for i in range(len(y) - 1)]       # N−1 个独立相对差
def lift(m, ds):
    n = len(ds) + 1
    last = -sum(ds)                                    # Σdi=0 → 第 N 个相对差
    return [m + d for d in ds] + [m + last]            # 耦合补全

for y in [[F(1), F(3)], [F(1), F(3), F(8)], [F(2), F(2), F(2), F(6)], [F(1), F(4), F(9), F(16)]]:
    m = proj(y); ds = rel(y)
    recon = lift(m, ds)
    print('y=%s → π=%s, 相对差=%s → 重建=%s  ==y %s' % (y, m, ds, recon, recon == y))
    assert recon == y, (y, recon)

# 投影丢：不同 y 相同均值
y1 = [F(1), F(3), F(5)]
y2 = [F(3), F(3), F(3)]
proj_not_inj = (proj(y1) == proj(y2)) and (y1 != y2)
print('投影丢 N−1 相对: π(%s)=%s=π(%s) 但 y1≠y2 => %s' % (y1, proj(y1), y2, proj_not_inj))
print('couple_lift_n ok=%s' % proj_not_inj)
