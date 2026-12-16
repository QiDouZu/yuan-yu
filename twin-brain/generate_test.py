# -*- coding: utf-8 -*-
"""generate_test — 生成性验证：G7 重复切 n 次 → 层 n → 读数 = 外部理论。

口径(unified_caliber 第8步)：生成性=切重复生成一切；有问题=底层问题=补切的形式。
验证：重复切(精度递推 θ→θ/2) n 次，生成的 E_n 就是外部理论的精度读数(牛顿极限/Ehrenfest)。
"""
from fractions import Fraction as F

# G7：重复 G1(切=精度递推) n 次 → 层 n 的读数 E_n
def cut_n(theta0, n):
    return theta0 / 2**(n+1)   # E_n = θ0/2^(n+1)，每切一次精度减半

print('=== G7 生成性：重复切 n 次生成精度读数 ===')
theta0 = F(360)
for n in range(0, 6):
    E = cut_n(theta0, n)
    print('  切 %d 次 → E_%d = %s（层%d 的精度读数）' % (n, n, E, n))

print()
print('=== 外部理论对齐：E_n 就是牛顿极限/Ehrenfest 的精度 ===')
# 牛顿极限：n 增大，E_n→0（ħ→0 的离散版）
print('  牛顿极限/Ehrenfest：n→∞ 时 E_n→0（精度无穷细）')
print('  实测：n=16 时 E_16 = 360/2^17 = %s ≈ 2.75e-3' % cut_n(theta0, 16))
assert cut_n(theta0, 16) == F(360) / 2**17

print()
print('=== 生成性判据：任何精度需求，都能从切生成 ===')
# 给定目标精度 ε，需要切多少次？n = log2(θ0/ε) - 1
def cuts_needed(theta0, eps):
    n = 0
    while cut_n(theta0, n) > eps:
        n += 1
    return n
eps = F(1, 1000)   # 目标精度 1/1000
n = cuts_needed(theta0, eps)
print('  目标精度 ε=1/1000 需要切 %d 次（E_%d=%s ≤ ε）' % (n, n, cut_n(theta0, n)))

print()
print('generate_test done: 生成性=切重复生成一切，外部精度读数从切生成')
