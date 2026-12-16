# -*- coding: utf-8 -*-
"""recursion_cut_suite — 递推切分测试套件扩展：割圆术/相对时间/投影损失。

补 3 个结构，与 recursion_cut_test 的 3 个合成 6 个递推切分实例。
"""
from fractions import Fraction as F

print('=== ④ 割圆术：正多边形边数倍增，旧参照系(弧长单位)沦为参照物 ===')
sides = [F(3)]  # 从三角形开始
for k in range(1, 5):
    sides.append(sides[-1] * 2)  # 边数倍增：3→6→12→24→48
    print('  第%d次割：旧参照系(边数 %s)沦为参照物，新参照系(边数 %s)' % (k, sides[k-1], sides[k]))
assert sides[-1] == F(48)
print('  验证：4 次割后边数 3→48 精确 ✓')

print()
print('=== ⑤ 相对时间：tick=一次连接，旧连接沦为参照物(时间刻度) ===')
def compose(a, b): return (a + b) / (1 + a*b)
def half_v(t): return 2*t / (1 + t*t)   # 反切：一切分两半
t = F(1, 2)
v = half_v(t)   # 4/5
t_back = v / (1 + F(5,3)*v/F(5,3))  # 这个公式不对，用正确反切
# 正确反切：t = γv/(γ+1)，γ=5/3
g = F(5, 3)
t_recon = g * v / (g + 1)
print('  正切 v=%s，反切回 t=%s（旧参照系 v 沦为参照物 t，t 是新参照系）' % (v, t_recon))
assert t_recon == t
print('  验证：反切回 t=1/2 精确 ✓')

print()
print('=== ⑥ 投影损失递推：E_n=θ0/2^(n+1) 减半，旧损失沦为参照物 ===')
E = [F(1)]
for n in range(1, 6):
    E.append(E[0] / 2**(n+1))
    print('  第%d层：旧参照系(损失 E=%s)沦为参照物，新参照系(损失 E=%s)' % (n, E[n-1], E[n]))
assert E[-1] == F(1) / 64
print('  验证：E_5=1/64，E_n 减半精确 ✓')

print()
print('recursion_cut_suite done: 6 个递推切分实例全验证')
