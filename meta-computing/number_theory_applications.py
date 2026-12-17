# -*- coding: utf-8 -*-
"""
number_theory_applications.py —— 用可改的数论原理（base/lift），补齐 JEPA 和类生物计算

不是套 3n+1，是「切=÷base、配对=base个一组、跳步、升维+补配对、不变量=收缩根」这套可改原理。
"""
import sys
sys.path.insert(0, ".")
from number_theory_principles import NumberTheoryUnit

print("=== 1. JEPA 补齐（用原理，不变量 = 收缩根 base 的幂）===")
print()
print("JEPA：语义=不变量，预测=等变量，相对 frame，慢变锚")
print("数论原理（base/lift 可改）：")
print("  语义（不变量）= 收缩根（base 的幂的核 = 1）")
print("  预测（等变量）= 变换（切 ÷base / 升维 ×lift / 补配对）")
print("  相对 frame = 类（mod base）")
print("  慢变锚 = base 的幂（收缩根，与 base 无关的不变量）")
print()
for base, lift in [(2, 3), (3, 4), (10, 3)]:
    u = NumberTheoryUnit(base=base, lift=lift)
    # 不变量：base 的幂的核都是 1
    roots = [u.invariant(base ** k) for k in range(1, 5)]
    all_one = all(r == 1 for r in roots)
    print(f"  base={base}: 收缩根 {roots}，全部=1（语义不变量）{'✓' if all_one else '✗'}")

print()
print("=== 2. 类生物计算（用原理，不是冰雹特征）===")
print()
print("储层 = 原理组合（配对/切/跳步/升维补配对/不变量）")
print("DNA = base 进制（base 可改，不是写死 mod4）")
print("酶催化 = 补配对（降低活化能，补到 base 整除）")
print("温度 = 不变量（收缩根，稳态）")
print()

# DNA = base 进制编码（base 可改）
def dna_encode(n, base):
    digits = []
    m = n
    while m > 0:
        digits.append(m % base)
        m //= base
    return digits  # base 进制的各位

print("DNA = base 进制（可改）：")
for base in [2, 3, 4, 10]:
    enc = dna_encode(85, base)
    print(f"  n=85, base={base}: 进制表示 {enc}")

print()
# 酶催化 = 补配对（base 可改）
print("酶催化 = 补配对（补到 base 整除，降低活化能）：")
for base in [2, 3, 10]:
    u = NumberTheoryUnit(base=base, lift=3)
    for n in [7, 11, 13]:
        completed = u.complete(n)
        print(f"  base={base}: {n} 补配对 → {completed}（+{completed-n} 到 base 整除）")
        break

print()
print("=== 结论 ===")
print("JEPA 补齐 + 类生物计算，全部用「可改原理」（base/lift），不是写死的 3n+1。")
print("语义=不变量=收缩根（base 幂），DNA=base 进制，酶=补配对，温度=不变量。")
print("base/lift 可改，原理可复用、可测试。")
