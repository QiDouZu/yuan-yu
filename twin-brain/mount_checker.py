# -*- coding: utf-8 -*-
"""mount_checker v2 — 维度挂载检查器：区分两种不变。

① 群作用不变（不变量=参照物）：I(g·x)=I(x)，换轴(群作用)不动。
② 投影不动点（幂等）：π(πx)=πx，投影两次=一次（参照物是投影的不动点）。
口径：参考系=轴数；参照物=不变量；投影=参照物在参考系下的读数。
"""
from fractions import Fraction as F

def check_invariant(name, dim, xs, invariant, transform):
    ok = all(invariant(transform(x)) == invariant(x) for x in xs)
    print('[①不变量] %s | %d轴 | 换轴不变=%s' % (name, dim, ok))
    return ok

def check_idempotent(name, xs, proj):
    ok = all(proj(proj(x)) == proj(x) for x in xs)
    print('[②投影不动点] %s | 幂等 π(πx)=πx = %s' % (name, ok))
    return ok

r1, r2 = [], []

# ① 群作用不变（不变量）
def H_qp(qp): q,p = qp; return (p*p+q*q)/2
def rot_qp(qp): q,p = qp; c,s=F(3,5),F(4,5); return (c*q-s*p, s*q+c*p)
r1.append(check_invariant('谐振子E', 2, [(F(1),F(2)),(F(3),F(4))], H_qp, rot_qp))

def s2(tx): t,x = tx; return t*t-x*x
def boost_tx(tx): t,x = tx; g,v=F(5,3),F(4,5); return (g*t-g*v*x, -g*v*t+g*x)
r1.append(check_invariant('SR s²', 2, [(F(1),F(0)),(F(5),F(4))], s2, boost_tx))

def norm_q(q): a,b,c,d = q; return a*a+b*b+c*c+d*d
def rot_q(q): a,b,c,d = q; c1,s1=F(3,5),F(4,5); return (c1*a-s1*b, s1*a+c1*b, c, d)
r1.append(check_invariant('SU(2)N', 4, [(F(3,5),F(4,5),F(0),F(0))], norm_q, rot_q))

def energy(x): return sum(v*v for v in x)
def dft_perm(x): return x[1:]+x[:1]
r1.append(check_invariant('DFT能量', 4, [(F(1),F(2),F(3),F(4))], energy, dft_perm))

def prob_sum(p): return sum(p)
def markov_step(p): n=len(p); return [p[(i-1)%n]/2+p[(i+1)%n]/2 for i in range(n)]
r1.append(check_invariant('马尔可夫Σp', 3, [(F(1,3),F(1,3),F(1,3)),(F(1,2),F(1,4),F(1,4))], prob_sum, markov_step))

# ② 投影不动点（幂等）
def renormalize(p): s=sum(p); return [v/s for v in p]
r2.append(check_idempotent('归一化Σp=1', [(F(1),F(2),F(3)),(F(3),F(1),F(2))], renormalize))

def mean_proj(y): m=sum(y)/len(y); return [m]*len(y)
r2.append(check_idempotent('均值投影π', [(F(1),F(3)),(F(2),F(2),F(6))], mean_proj))

print()
print('① 群作用不变(不变量): %d/%d' % (sum(r1), len(r1)))
print('② 投影不动点(幂等): %d/%d' % (sum(r2), len(r2)))
