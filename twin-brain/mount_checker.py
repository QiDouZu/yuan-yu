# -*- coding: utf-8 -*-
"""mount_checker — 维度挂载检查器：给定结构，数变量(维度=轴数+惯性非惯性) + 找不变量(群作用不动点=投影读数)。

口径(axes_reference.json)：参考系=轴数+惯性非惯性；参照物=参考系的投影；不变量=换轴(群作用)不变 I(g·x)=I(x) 是投影不动点读数。
检查器 = 纯代数判定，不依赖自然语言。
"""
from fractions import Fraction as F

def check(name, dim, xs, invariant, transform):
    # dim=变量数(轴数), xs=变量取值, invariant=不变量函数, transform=群作用
    ok = all(invariant(transform(x)) == invariant(x) for x in xs)
    print('[%s] 维度=%d轴 | 不变量=%s | 换轴不变=%s' % (name, dim, invariant.__name__, ok))
    return ok

# 例1：谐振子 H(q,p)=(p²+ω²q²)/2，变量(q,p) 2轴，不变量=能量E，群作用=辛流旋转
def H_qp(qp):
    q, p = qp
    return (p*p + q*q) / 2
def rotate_qp(qp):
    q, p = qp
    c, s = F(3,5), F(4,5)
    return (c*q - s*p, s*q + c*p)
check('谐振子', 2, [(F(1),F(2)),(F(3),F(4)),(F(1,2),F(2,3))], H_qp, rotate_qp)

# 例2：SR s²=t²−x²，变量(t,x) 2轴，不变量=s²，群作用=boost
def s2(tx):
    t, x = tx
    return t*t - x*x
def boost_tx(tx):
    t, x = tx
    g = F(5,3)  # γ=5/3, v=4/5
    v = F(4,5)
    return (g*t - g*v*x, -g*v*t + g*x)
check('SR光锥', 2, [(F(1),F(0)),(F(5),F(4)),(F(3),F(1))], s2, boost_tx)

# 例3：SU(2) N(q)=a²+b²+c²+d²，变量(a,b,c,d) 4轴，不变量=N，群作用=单位四元数乘
def norm_q(q):
    a, b, c, d = q
    return a*a + b*b + c*c + d*d
def rotate_q(q):
    a, b, c, d = q
    c1, s1 = F(3,5), F(4,5)
    return (c1*a - s1*b, s1*a + c1*b, c, d)
check('SU(2)范数', 4, [(F(3,5),F(4,5),F(0),F(0)),(F(1),F(0),F(0),F(0))], norm_q, rotate_q)

print('mount_checker done')
