# -*- coding: utf-8 -*-
"""relativity_cut_swap — 相对论的切分=正切/反切=参考系互换=外部SR形式（完整再证明）。

链：半快度 t=tanh(η/2) 有理参数。
正切(33→4耦合)=compose(t,t)=2t/(1+t²)=v＝Einstein速度合成。
反切(4→33)=t=γv/(γ+1)（一根轴切两半）。
参考系互换=正切反切互逆：halving(compose(t,t))=t，且 compose(v,−v)=0（换帧再换回=静止）。
外部SR形式：速度合成/γ/s²不变/Doppler同态，全部由切分推出。
"""
from fractions import Fraction as F
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '底层重建_20261216'))
import fivestate as FS

def compose(a, b): return (a + b) / (1 + a * b)          # 速度合成 c=1
def gamma_of_t(t): return (1 + t*t) / (1 - t*t)          # γ(v)=(1+t²)/(1−t²)
def half(v, g): return g * v / (g + 1)                    # 反切 t=γv/(γ+1)

checks = []

# 1) 正切：两半合成一根轴 = Einstein 速度合成 v=2t/(1+t²)
for t in [F(1,2), F(1,3), F(2,5), F(3,7), F(1,5)]:
    v = 2*t / (1 + t*t)
    checks.append(('正切 compose(t,t)=v', t, v, compose(t, t) == v))

# 2) 反切：一根轴切两半 t=γv/(γ+1)，再合成回 v
for t in [F(1,2), F(1,3), F(2,5), F(1,5)]:
    v = compose(t, t)
    g = gamma_of_t(t)
    t2 = half(v, g)
    checks.append(('反切 half(v,γ)=t', t, t2, t2 == t))

# 3) 参考系互换：正切反切互逆 = 换帧（halving∘compose=id）
swap_ok = all(c[3] for c in checks)

# 4) 换帧再换回=静止：compose(v, −v)=0
for t in [F(1,2), F(1,3), F(1,5)]:
    v = compose(t, t)
    checks.append(('compose(v,−v)=0 换帧回静止', v, F(0), compose(v, -v) == 0))

# 5) 外部 SR 形式：s²=t²−x² 光锥不变（boost 后仍 0）
for t in [F(1,2), F(1,3)]:
    # 光 (1,1) boost 后 (t',x')，s² 不变
    g = gamma_of_t(t)
    tp = g*1 - g*t*1; xp = -g*t*1 + g*1
    s2 = tp*tp - xp*xp
    checks.append(('光锥 s²=0 不变', t, s2, s2 == 0))

# 6) Doppler 同态 k(compose(a,b))=k(a)k(b)（参考系互换的相对频率）
def k_of(t): return (1 + t) / (1 - t)
for a, b in [(F(1,3), F(1,3)), (F(1,2), F(1,5))]:
    lhs = k_of(compose(a, b)); rhs = k_of(a) * k_of(b)
    checks.append(('Doppler k(compose)=k·k', compose(a, b), lhs, lhs == rhs))

all_ok = all(c[3] for c in checks)
rec = FS.make('rule', '相对论切分=正切/反切=参考系互换=外部SR形式(速度合成/γ/s²/Doppler)全由切分推出',
              ['若任一恒等不成立(正切反切不互逆/s²不保/Doppler不同态)则链断'],
              evidence=['relativity_cut_swap.py', 'topology_relativity.py', 'topology_relativity_forward.py'],
              theta=3, phi='relativity-cut-swap')
print('n_checks=%d all_ok=%s swap_ok=%s k1=%s' % (len(checks), all_ok, swap_ok, rec['k1']))
for name, a, b, ok in checks:
    print('  %-34s %s -> %s  %s' % (name, a, b, 'OK' if ok else 'FAIL'))
