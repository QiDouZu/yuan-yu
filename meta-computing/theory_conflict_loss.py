# -*- coding: utf-8 -*-
"""theory_conflict_loss — 两套理论冲突时，差值 = 投影损失（Fraction 证明）。

两套理论：A(切 n 次,粗)、B(切 n+1 次,细)，读数分别是误差 E_n、E_{n+1}。
冲突差值 = E_n − E_{n+1} = 投影损失（相邻层的差，减半收敛）。
漏报/误报的命名（低于/高于当前当参照物）待阿余定符号，这里先证核心：差值=损失、减半收敛。
"""
from fractions import Fraction as F

def E(theta0, n): return F(theta0) / 2**(n+1)

print('=== 两套理论冲突差值 = 投影损失（减半收敛）===')
theta0 = F(360)
gaps = []
for n in range(1, 8):
    pA = E(theta0, n)     # 理论A(切n,粗)读数
    pB = E(theta0, n+1)   # 理论B(切n+1,细)读数
    gap = pA - pB         # 冲突差值=投影损失
    gaps.append(gap)
    print('  n=%d: A=%s B=%s 差值(投影损失)=%s' % (n, pA, pB, gap))

print()
print('=== 差值减半：gap(n) = gap(n+1) * 2 ===')
ok = True
for i in range(len(gaps)-1):
    halved = (gaps[i] == gaps[i+1] * 2)
    ok = ok and halved
    print('  gap[%d]=%s = 2 × gap[%d]=%s → %s' % (i, gaps[i], i+1, gaps[i+1], halved))
assert ok

print()
print('=== 投影损失 = 相邻层读数差 = 后一层读数（E_{n+1}）===')
for n in [1, 3, 5]:
    pA, pB = E(theta0, n), E(theta0, n+1)
    print('  n=%d: E_n − E_{n+1} = %s = E_{n+1} = %s → %s' % (n, pA - pB, pB, (pA - pB) == pB))
    assert (pA - pB) == pB

print()
print('theory_conflict_loss done: 两套理论冲突差值 = 投影损失，减半收敛 ✓')
