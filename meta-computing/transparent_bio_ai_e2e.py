# -*- coding: utf-8 -*-
"""
transparent_bio_ai_e2e.py —— 透明仿生 AI 端到端（四大能力一条链）

流程：输入 → 记忆(DNA编码) → 语义(奇数核) → 检索(语义) → 学习(进化) → 输出
透明：全程记录，每步可查、可追溯、可回滚。
"""
import sys, hashlib, random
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
    return unit.invariant(n)

class TransparentBioAI:
    def __init__(self):
        self.memory = {}
        self.ledger = []  # 透明账本：每步记录

    def log(self, step, detail):
        """透明：记录每一步（可查、可追溯）"""
        entry = (len(self.ledger), step, detail)
        self.ledger.append(entry)
        return entry

    def process(self, n):
        """端到端：记忆→语义→检索→输出，全程透明"""
        self.log("输入", f"n={n}")
        # 1. 记忆：DNA 编码
        d = dna(n)
        self.log("记忆编码", f"DNA={d}")
        # 2. 语义：奇数核
        s = semantic(n)
        self.log("语义", f"奇数核={s}")
        # 3. 检索：语义最接近的记忆
        if self.memory:
            best = min(self.memory.items(), key=lambda kv: abs(semantic(kv[1]) - s))
            self.log("检索", f"最接近「{best[0]}」(语义{semantic(best[1])})")
            result = best[0]
        else:
            self.log("检索", "无记忆（空库）")
            result = None
        # 4. 输出
        self.log("输出", f"结果={result}")
        return {'dna': d, 'semantic': s, 'retrieved': result, 'ledger_len': len(self.ledger)}

    def rollback(self, k):
        """回滚：撤销最后 k 步"""
        for _ in range(k):
            if self.ledger:
                self.ledger.pop()
        return self.ledger[-1] if self.ledger else None


print("=== 透明仿生 AI 端到端（四大能力一条链）===")
print()
ai = TransparentBioAI()

# 先存入记忆（阿深人格）
for name, n in [("鲸落的痕迹", 5), ("高三的遗书", 21), ("第三排", 85)]:
    ai.memory[name] = n

print("已有记忆：鲸落的痕迹(5)、高三的遗书(21)、第三排(85)")
print()

print("处理 n=21（端到端，全程透明）：")
result = ai.process(21)
print(f"  输出：DNA={result['dna']}，语义={result['semantic']}，检索到「{result['retrieved']}」")
print()
print("透明账本（每步可查）：")
for idx, step, detail in ai.ledger:
    print(f"  步{idx}: [{step}] {detail}")

print()
print("回滚 3 步（撤销到「语义」）：")
ai.rollback(3)
print(f"  回滚后账本最后一步：{ai.ledger[-1] if ai.ledger else '空'}")

print()
print("=== 结论 ===")
print("端到端一条链：输入→记忆编码→语义→检索→输出，全程透明（账本可查、可回滚）")
print("四大能力整合：记忆(DNA) + 语义(奇数核) + 检索 + 透明(账本)")
print("这是透明仿生 AI 的完整 demo（不是黑箱，每步有账本）。")
