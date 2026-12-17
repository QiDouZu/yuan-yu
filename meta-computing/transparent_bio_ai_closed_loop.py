# -*- coding: utf-8 -*-
"""
transparent_bio_ai_closed_loop.py —— 透明仿生 AI 完整闭环（记忆+语义+学习+透明）

闭环：输入 → 检索记忆（语义）→ 命中则输出；未命中则进化学习（训练分类器）→ 输出
透明：全程账本，学习每代权重可查、可回滚。
"""
import sys, random
sys.path.insert(0, ".")
from number_theory_principles import NumberTheoryUnit

unit = NumberTheoryUnit(base=2, lift=3)

def digits(n, base=10):
    ds = []
    while n > 0:
        ds.append(n % base)
        n //= base
    return ds

def dna(n, base=2):
    ds, m = [], n
    while m > 0:
        ds.append(m % base)
        m //= base
    return ds

def semantic(n):
    return unit.invariant(n)

def feats(n):
    s = sum(digits(n))
    return [s, len(digits(n))]

class TransparentBioAI:
    def __init__(self):
        self.memory = {}   # name -> n
        self.weights = None  # 学习到的分类权重
        self.ledger = []

    def log(self, step, detail):
        self.ledger.append((len(self.ledger), step, detail))

    def remember(self, name, n):
        self.memory[name] = n
        self.log("记忆", f"「{name}」n={n}，DNA={dna(n)}，语义={semantic(n)}")

    def retrieve(self, n):
        if not self.memory:
            return None
        best = min(self.memory.items(), key=lambda kv: abs(semantic(kv[1]) - semantic(n)))
        return best[0], abs(semantic(best[1]) - semantic(n))

    def learn(self, X, y, gens=60):
        """进化学习（从不会到会），透明记录每代"""
        self.log("学习开始", f"任务：mod3 分类，{len(X)} 样本")
        def acc(w):
            c = sum(1 for f, label in zip(X, y)
                    if (sum(wi*xi for wi, xi in zip(w, f)) % 3 + 3) % 3 == label)
            return c / len(y)
        pop = [[0, 0] for _ in range(40)]
        for gen in range(gens):
            scored = sorted(pop, key=lambda w: -acc(w))
            best = scored[0]
            if gen % 15 == 0:
                self.log("学习", f"代{gen}: 准确率 {acc(best):.0%}，权重 {best}")
            top = scored[:6]
            pop = list(top)
            while len(pop) < 40:
                parent = random.choice(top)
                child = [p + random.choice([-1,0,1]) for p in parent]
                pop.append(child)
        self.weights = sorted(pop, key=lambda w: -acc(w))[0]
        self.log("学习完成", f"权重 {self.weights}")

    def predict(self, n):
        """预测 mod 3（用学习到的权重）"""
        f = feats(n)
        return (sum(w*x for w, x in zip(self.weights, f)) % 3 + 3) % 3

    def process(self, n):
        self.log("输入", f"n={n}")
        hit = self.retrieve(n)
        if hit and hit[1] == 0:
            self.log("检索", f"精确命中「{hit[0]}」")
            result = hit[0]
        else:
            self.log("检索", f"未精确命中（最近「{hit[0] if hit else '无'}」距{hit[1] if hit else '-'}），走学习")
            result = f"mod3={self.predict(n)}（学习预测）"
        self.log("输出", f"结果={result}")
        return result

    def rollback(self, k):
        for _ in range(k):
            if self.ledger:
                self.ledger.pop()


print("=== 透明仿生 AI 完整闭环（记忆+语义+学习+透明）===")
print()
random.seed(42)
ai = TransparentBioAI()

# 1. 记忆（阿深人格）
for name, n in [("鲸落的痕迹", 5), ("高三的遗书", 21), ("第三排", 85)]:
    ai.remember(name, n)

# 2. 学习（进化训练 mod3 分类器，从不会到会）
train_n = list(range(1, 200))
ai.learn([feats(n) for n in train_n], [n % 3 for n in train_n])

print()
# 3. 闭环处理
print("闭环处理：")
for n in [21, 15, 100, 5]:
    r = ai.process(n)
    print(f"  n={n}: {r}")

print()
# 4. 透明账本（部分）
print("透明账本（关键步）：")
for idx, step, detail in ai.ledger:
    if step in ("输入", "检索", "输出", "学习开始", "学习完成"):
        print(f"  步{idx}: [{step}] {detail}")

print()
print("=== 结论 ===")
print("完整闭环：记忆 → 检索（命中则输出）→ 学习（未命中则进化预测）→ 输出")
print("透明：全程账本（记忆、学习每代、检索、输出），可回滚")
print("这是透明仿生 AI 的完整闭环 demo（记忆+语义+学习+透明，一条链）。")
