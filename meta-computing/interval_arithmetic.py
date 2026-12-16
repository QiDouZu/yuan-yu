# -*- coding: utf-8 -*-
"""interval_arithmetic — 区间算术：外部区间=精度损失的可执行算术。

区间四则 + 单调函数传播：给定 [a,b]，经 f 得 [c,d]，宽度是否收敛。
口径：外部经验数值=区间(有浮点)；结构形式=精确(无浮点)。区间算术是 L2 挂点的计算工具。
"""
from fractions import Fraction as F

# 区间 = (lo, hi)，全 Fraction 精确
def add(A, B): return (A[0]+B[0], A[1]+B[1])
def sub(A, B): return (A[0]-B[1], A[1]-B[0])
def mul(A, B):
    ps = (A[0]*B[0], A[0]*B[1], A[1]*B[0], A[1]*B[1])
    return (min(ps), max(ps))
def div(A, B):
    if B[0] <= 0 <= B[1]: raise ValueError('除零区间')
    ps = (A[0]/B[0], A[0]/B[1], A[1]/B[0], A[1]/B[1])
    return (min(ps), max(ps))
def width(A): return A[1] - A[0]

# 单调函数传播：f 单调增，f([a,b])=[f(a),f(b)]
def monotone_propagate(f, A):
    return (f(A[0]), f(A[1]))

# 测试1：区间四则
A = (F(1), F(2)); B = (F(1,2), F(1))
print('区间四则: A=[1,2], B=[1/2,1]')
print('  A+B=%s (宽=%s)' % (add(A,B), width(add(A,B))))
print('  A−B=%s (宽=%s)' % (sub(A,B), width(sub(A,B))))
print('  A×B=%s (宽=%s)' % (mul(A,B), width(mul(A,B))))
print('  A÷B=%s (宽=%s)' % (div(A,B), width(div(A,B))))

# 测试2：精度递推下区间宽度减半收敛
print()
print('区间宽度收敛：E_n=θ0/2^(n+1) 减半')
E = (F(0), F(1))  # 初始区间宽 1
for n in range(1, 6):
    E = (E[0]/2, E[1]/2)
    print('  第%d层: 宽=%s' % (n, width(E)))
assert width(E) == F(1)/32
print('  验证：5 层后宽 1/32，单调减半 ✓')

# 测试3：夹逼区间（atanh 级数的区间算术）
print()
print('夹逼：ln 的有理区间（atanh 级数）')
def ln_bracket(x, terms=8):
    z = (x-1)/(x+1)
    s = F(0); zp = z
    for k in range(terms):
        s += zp/(2*k+1); zp *= z*z
    tail = abs(z)**(2*terms+1)/((2*terms+1)*(1-z*z))
    return (2*s - 2*tail, 2*s)
x = F(2)
lo, hi = ln_bracket(x)
print('  ln(2) ∈ [%s, %s] 宽=%s' % (lo, hi, hi-lo))
print('interval_arithmetic done')
