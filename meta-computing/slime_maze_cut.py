# -*- coding: utf-8 -*-
# 黏菌迷宫法 Fraction 验证：流量高的路径增强(加轴)、低的收缩(减轴)、阈值=一类/二类错误
from fractions import Fraction as F

print('=== 黏菌流量模型：最短路径增强，死路收缩 ===')
# 两条路径：短(流量高) 长(流量低)
# 电导更新 dD/dt = |Q| - D（高流量增强，低流量收缩）
def update(D, Q, threshold):
    return D + (abs(Q) - threshold) * F(1, 10)

D_short = F(1, 2)   # 短路径电导
D_dead = F(1, 2)    # 死路电导
threshold = F(1, 2)
Q_short = F(1)      # 短路径流量高
Q_dead = F(0)       # 死路流量低(0)

for t in range(5):
    D_short = update(D_short, Q_short, threshold)
    D_dead = update(D_dead, Q_dead, threshold)
    print('t=%d: 短路径电导=%s 死路电导=%s' % (t, D_short, D_dead))

print()
print('=== 对应切：增强=加轴(升维)，收缩=减轴(投影)，阈值=一类/二类错误 ===')
print('短路径增强(电导增) = 加轴不丢')
print('死路收缩(电导减) = 减轴投影丢')
print('阈值 = 一类/二类错误的分界：高于阈值=误报(多算)，低于=漏报(漏掉)')
assert D_short > D_dead
print('验证：短路径电导 > 死路电导（收缩到最短路径=投影不动点）✓')
