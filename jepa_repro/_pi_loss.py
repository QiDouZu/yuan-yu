from fractions import Fraction as F
from math import sin, pi, tan

print('=== 内接正多边形：每次切分的损失 ===')
print('单位圆，内接正 2^n 边形：')
print('  弦长(每条边) l_n = 2*sin(pi/2^n)')
print('  周长 L_n = 2^(n+1)*sin(pi/2^n)')
print('  圆周长 = 2*pi')
print()
for n in range(2, 12):
    sides = 2 ** n
    chord = 2 * sin(pi / sides)
    arc = 2 * pi / sides
    per_edge_loss = arc - chord
    total_loss = sides * per_edge_loss
    print(f'n={n:2d} sides={sides:4d} chord={chord:.6f} arc={arc:.6f} edge_loss={per_edge_loss:.3e} total_loss={total_loss:.6f}')

print()
print('=== 每次切分（边数翻倍），总损失变化 ===')
prev = None
for n in range(2, 12):
    sides = 2 ** n
    chord = 2 * sin(pi / sides)
    total = sides * (2*pi/sides - chord)
    if prev is not None:
        print(f'n={n:2d} total_loss={total:.6f} ratio={prev/total:.6f}')
    prev = total

print()
print('=== 角度减半：theta_n = pi/2^(n-1)（从半圆 pi 开始）===')
for n in range(1, 8):
    theta = pi / 2 ** (n - 1)
    print(f'cut {n}: theta = {theta:.6f} = pi/{2**(n-1)}')

print()
print('=== 结论 ===')
print('初始角度 = pi（半圆直径），每次减半：pi -> pi/2 -> pi/4 ...')
print('每次切分损失的角度 = 当前角度的一半，不是恒等于 pi')
print('第一次损失 pi/2，第二次 pi/4，递减，每次减半（一阶）')
print('但周长误差是二阶（每次除以4），两者不同')
