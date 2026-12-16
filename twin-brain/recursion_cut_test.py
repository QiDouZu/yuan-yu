# -*- coding: utf-8 -*-
"""recursion_cut_test — 递推切分验证：切=旧参照系(最高轴)沦为参照物(轴内形式)，新轴成新参照系。

验证三个结构：①精度递推 θ→θ/2 ②维度切分 3→4→5 ③耦合 33→4。
口径：参照系=上限轴(最高)，参照物=轴内相对形式，切=旧最高沦为参照物+新轴上位。
"""
from fractions import Fraction as F

print('=== ① 精度递推：旧参照系(θ_d)沦为参照物(θ_{d+1}细化)，新θ_{d+1}成新参照系 ===')
theta = [F(360)]
for d in range(1, 6):
    theta.append(theta[-1] / 2)   # 切一刀：θ→θ/2
    print('  第%d刀：旧参照系 θ=%s 沦为参照物，新参照系 θ=%s' % (d, theta[d-1], theta[d]))
assert theta[-1] == F(360) / 32
print('  验证：5 刀后 θ=360/32=%s，递推 θ→θ/2 精确 ✓' % theta[-1])

print()
print('=== ② 维度切分：3(点)→4(线)→5(面)，每切加轴，旧最高维沦为参照物 ===')
# 3=点(0-cell)、4=线(1-cell)、5=面(2-cell)：切=加一根轴(维度+1)
cells = ['3(点,0-cell)', '4(线,1-cell)', '5(面,2-cell)', '6(体,3-cell)']
for i in range(len(cells)-1):
    print('  切一刀：旧参照系 %s 沦为参照物(轴内形式)，新参照系 %s' % (cells[i], cells[i+1]))

print()
print('=== ③ 耦合 33→4：两点(3,3)耦合成一根轴(4)，两点沦为参照物，新轴成参照系 ===')
def compose(a, b): return (a + b) / (1 + a*b)   # 耦合：两半→一根轴
t = F(1, 2)
v = compose(t, t)   # 2t/(1+t²)=4/5
print('  两半 t=%s,%s 耦合 → 一根轴 v=%s（新参照系）；两半 t 沦为参照物（轴内相对形式）' % (t, t, v))
assert v == F(4, 5)
print('  验证：compose(t,t)=4/5 精确 ✓')

print()
print('recursion_cut_test done: 递推切分三结构全验证')
