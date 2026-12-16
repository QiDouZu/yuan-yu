# -*- coding: utf-8 -*-
"""couple_lift — 耦合接入验证：投影丢相对 vs 耦合(加相对差轴)补全。

命题：投影 π(y)=(a+b)/2 丢相对差 Δ=b−a，导致 π([1,3])=π([2,2]) 接不完整；
耦合 = 加相对差轴，(π,Δ) 唯一重建 y=[π−Δ/2, π+Δ/2] 接完整。
回应阿余诊断：看到无法接入=该用耦合升维补，不是继续同维投影逼近。
"""
from fractions import Fraction as F

def proj(y): return sum(y) / len(y)          # 投影 π（同维降轴，丢相对）
def rel(y): return y[1] - y[0]               # 相对差 Δ（G4 相对关系）
def lift(p, d): return [p - d/2, p + d/2]    # 耦合（加相对差轴，补全）

y1 = [F(1), F(3)]
y2 = [F(2), F(2)]

# 定理A：投影丢（不是单射）
proj_not_inj = (proj(y1) == proj(y2)) and (y1 != y2)
print('定理A 投影丢: proj([1,3])=%s = proj([2,2])=%s, 但 [1,3]≠[2,2] => %s' % (proj(y1), proj(y2), proj_not_inj))

# 定理B：耦合补（(π,Δ) 唯一重建）
p1, d1 = proj(y1), rel(y1)
recon = lift(p1, d1)
couple_reconstructs = (recon == y1)
print('定理B 耦合补: (π=%s, Δ=%s) → lift = %s == y1 => %s' % (p1, d1, recon, couple_reconstructs))

# 唯一性：给定 (p,δ)，lift(p,δ) 唯一
unique = lift(proj(y2), rel(y2)) == y2
print('唯一性: lift(π(y2),Δ(y2))=%s == y2 => %s' % (lift(proj(y2), rel(y2)), unique))

ok = proj_not_inj and couple_reconstructs and unique
print('couple_lift ok=%s' % ok)
