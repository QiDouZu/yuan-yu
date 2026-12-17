from fractions import Fraction as F
from math import sin, pi, log

print('=== 割圆术：2^n 边形逼近圆，看误差衰减率和 2π ===')
print()
print('内接正 2^n 边形周长 L_n = 2^(n+1) · sin(π/2^n)')
print('极限 L_n → 2π（圆周长）')
print()
for n in range(2, 16):
    sides = 2 ** n
    L = sides * 2 * sin(pi / sides)
    err = 2 * pi - L
    print(f'n={n:2d}  边数={sides:6d}  周长L={L:.10f}  误差={err:.3e}')

print()
print('=== 误差衰减率（每切一次，误差缩小几倍） ===')
prev = None
for n in range(2, 16):
    sides = 2 ** n
    L = sides * 2 * sin(pi / sides)
    err = 2 * pi - L
    if prev is not None:
        ratio = prev / err
        print(f'n={n:2d}  误差比(上一步/这一步)={ratio:.6f}')
    prev = err

print()
print('=== 关键：2 是二分底数，2π 是圆的周期 ===')
print('口径 E_n = θ0/2^(n+1)：底数 2（离散二分，无损卦限）')
print('Unruh T = a/(2π)：周期 2π（连续圆，有损投影）')
print('割圆术：2^n 边形（底数 2）→ 圆（2π），误差减半的平方')
print()
print('=== 2π 的来源：欧几里得时间周期 β = 2π/a ===')
print('Rindler 视界温度 T = 1/β = a/(2π)')
print('2π 来自「绕一圈」= 圆的一整圈（角频率 ω 的周期）')
print('口径的 2 来自「二分」= 轴的正负两半（频率 f 的±符号）')
print()
print('=== 结论：2π 不是归一化差，是离散→连续的过渡 ===')
print('离散切分（无损）：底数 2，卦限 2^n，总损失 Σ2^-(n+1)=1')
print('连续投影（有损）：底数 2π，割圆逼近，总损失 ∫=1/ln2')
print('两者的桥 = 割圆术：2^n 边形无穷逼近圆，但永远差一点（2π 到不了）')
print('这印证：符号无损（离散二分）vs 展开有损（连续逼近圆）')