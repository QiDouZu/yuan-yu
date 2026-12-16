# -*- coding: utf-8 -*-
# 多维二进制六行公式验证：θ减半=精度递推，S=2^n=轴切×2，降维2对1=投影丢相对
from fractions import Fraction as F

print('=== 六行公式 ===')
for n in range(1, 9):
    theta = F(360) / 2**(n-1)
    S = 2**n
    P = 2**(n-1)
    print('n=%d: theta=%s S=%d P=%d' % (n, theta, S, P))

print()
print('=== theta 减半 = 精度递推 ===')
for n in range(1, 8):
    assert F(360)/2**n == (F(360)/2**(n-1))/2
print('theta(n+1)=theta(n)/2 精确 OK')

print('=== S=2^n = 轴切×2 ===')
for n in range(1, 8):
    assert 2**(n+1) == 2**n * 2
print('S(n+1)=2*S(n) 精确 OK')

print('=== 降维 2 对 1 = 投影丢相对 ===')
for n in range(1, 8):
    assert 2**(n+1) // 2**n == 2
print('降维 2 对 1 OK')

print('multidim_six_formula done')
