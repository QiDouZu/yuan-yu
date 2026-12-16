# -*- coding: utf-8 -*-
"""moment_lift — 耦合接入真实结构：矩的投影丢 / 耦合补。

投影=只看 m1(均值)丢分布；耦合=补 m2(二阶矩)等轴重建分布。
这是热力学/统计「投影丢、耦合补」的实例（比 couple_lift 的 toy 更真实）。
"""
from fractions import Fraction as F

def m1(p): return sum(p) / len(p)                    # 一阶矩(均值)=投影
def m2(p): return sum(v*v for v in p) / len(p)       # 二阶矩=补的第一根轴

# 投影丢：不同分布相同 m1
A = [F(1), F(3)]      # m1=2, m2=5
B = [F(2), F(2)]      # m1=2, m2=4
print('投影丢: m1(%s)=%s = m1(%s)=%s, 但分布不同 => %s' % (A, m1(A), B, m1(B), m1(A)==m1(B) and A!=B))

# 耦合补：补 m2 区分
print('耦合补: m2(%s)=%s ≠ m2(%s)=%s => 补二阶矩轴区分 => %s' % (A, m2(A), B, m2(B), m2(A)!=m2(B)))

# 一般化：N 个分布，补 m1..m_k 能区分到什么程度（矩唯一性）
def moments(p, k):
    return [sum(v**j for v in p) / len(p) for j in range(1, k+1)]

C = [F(1), F(2), F(4)]
D = [F(1), F(3), F(3)]
for k in [1, 2, 3]:
    print('补到 m%d 阶: %s vs %s => %s' % (k, moments(C,k), moments(D,k), '区分' if moments(C,k)!=moments(D,k) else '仍同'))

print('moment_lift done')
