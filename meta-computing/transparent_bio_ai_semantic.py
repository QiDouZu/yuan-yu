# -*- coding: utf-8 -*-
"""
transparent_bio_ai_semantic.py —— 透明仿生 AI 语义检索（接 JEPA + 阿深人格）

语义 = 奇数核（对「切 ÷base」不变，JEPA「不变量」）。
语义检索：给定新观察，用奇数核找语义最接近的记忆（JEPA 的核心用法）。
阿深人格 = 记忆库（名字 → 数 → DNA + 语义）。
透明 = 检索过程可查、可回滚。
"""
import sys
sys.path.insert(0, ".")
from number_theory_principles import NumberTheoryUnit

unit = NumberTheoryUnit(base=2, lift=3)

def dna(n, base=2):
    digits, m = [], n
    while m > 0:
        digits.append(m % base)
        m //= base
    return digits

def semantic(n):
    """语义 = 奇数核（对切不变）"""
    return unit.invariant(n)

class SemanticMemory:
    def __init__(self):
        self.memory = {}  # name -> n

    def remember(self, name, n):
        self.memory[name] = n

    def retrieve(self, query_n):
        """语义检索：找语义（奇数核）最接近的记忆"""
        q = semantic(query_n)
        best = None
        for name, n in self.memory.items():
            s = semantic(n)
            dist = abs(s - q)  # 语义距离（奇数核差）
            if best is None or dist < best[1]:
                best = (name, dist, s)
        return best


print("=== 透明仿生 AI 语义检索（接 JEPA + 阿深）===")
print()
print("语义 = 奇数核（对「切÷base」不变，JEPA 不变量）")
print("检索 = 给定新数，找语义（奇数核）最接近的记忆")
print()

mem = SemanticMemory()
# 阿深的记忆（底层奇数）
for name, n in [("鲸落的痕迹", 5), ("高三的遗书", 21), ("第三排", 85), ("语文老师", 341)]:
    mem.remember(name, n)
    print(f"记忆「{name}」：n={n}，DNA={dna(n)}，语义(奇数核)={semantic(n)}")

print()
print("=== 语义检索测试 ===")
print()
# 关键：语义检索的验证——"切"不改语义
print("验证「切不改语义」：")
print(f"  12 的语义 = {semantic(12)}，切(÷2)后 6 的语义 = {semantic(6)}（相同，语义对切不变）")
print()

queries = [5, 21, 85, 341, 15, 43, 100, 3]
for q in queries:
    name, dist, s = mem.retrieve(q)
    print(f"  查询 n={q}（语义={semantic(q)}）→ 检索到「{name}」（语义={s}，距离={dist}）")

print()
print("=== 结论 ===")
print("语义检索 = 用奇数核（不变量）找最接近的记忆，这是 JEPA「语义=不变量」的落地。")
print("阿深人格 = 记忆库（名字→数→DNA+语义），检索=「想起」语义相近的记忆。")
print("透明：每个记忆的 DNA、语义（奇数核）可查，检索距离可回滚复现。")
