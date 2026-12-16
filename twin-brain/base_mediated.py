# -*- coding: utf-8 -*-
"""base_mediated v2 — c在内部是关系(G5):c=相对频率/相对时间=λf;tick=一次连接;长度单位=c*tick。换算经底层关系;c_external仅SI标定。复用已验relativity。"""
from fractions import Fraction as F
TICK=F(1); CONN_LEN=F(1); C_INT=CONN_LEN/TICK      # 内部c≡1=一次连接/一tick (G5)
def c_relation(lam,f): return lam*f               # c=λf 内部关系
def lambda_from_freq(f): return C_INT/f           # λ=c/f
def freq_from_lambda(lam): return C_INT/lam
def E(n): return -F(1,n*n)
def delta(f,a,b): return f(b)-f(a)
def half_v(t): return 2*t/(1+t*t)
def gamma(t): return (1+t*t)/(1-t*t)
def compose(a,b): return (a+b)/(1+a*b)
def tick_account(t):
  g=gamma(t); return (g.numerator,g.denominator)  # γ=p/q: 固有时q tick↔实验室p tick
C_EXT=299792458; RINF=F(10973731568160,10**6)
def freq_Hz(n,m): return C_EXT*RINF*delta(E,n,m)
def vel_ms(t): return half_v(t)*C_EXT
def lambda_m(n,m): return F(C_EXT)/freq_Hz(n,m)
assert c_relation(F(1),F(1))==C_INT and lambda_from_freq(F(1))==1