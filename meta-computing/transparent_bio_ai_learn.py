# -*- coding: utf-8 -*-
"""
transparent_bio_ai_learn.py —— 透明仿生 AI 的真实学习（进化训练，验证）

任务：判断 n 是否质数（数论真实任务）。
特征 = 数论原理（奇数核、base进制位数、收敛步数、DNA首尾），不是冰雹路径统计。
学习 = 进化（突变权重 ±1 + 选择保留准确率高的）。
透明 = 每代最佳权重可查、可回滚。
"""
import sys, random
sys.path.insert(0, ".")
from number_theory_principles import NumberTheoryUnit

def is_prime(n):
    if n < 2:
        return 0
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return 0
    return 1

def features(n, unit):
    """数论原理特征（不是冰雹路径）"""
    return [
        unit.invariant(n),              # 奇数核（语义，对切不变）
        len(unit.dna(n)) if hasattr(unit, 'dna') else 0,
        n % unit.base,                  # 类（mod base）
        unit.converge(n)[1] if n > 1 else 0,  # 收敛步数（等变量）
        n % 2,                          # 奇偶
    ]

def dna(n, base):
    digits, m = [], n
    while m > 0:
        digits.append(m % base)
        m //= base
    return digits

unit = NumberTheoryUnit(base=2, lift=3)

def feats(n):
    return [
        unit.invariant(n),
        len(dna(n, unit.base)),
        n % unit.base,
        unit.converge(n)[1] if n > 1 else 0,
        n % 2,
    ]

print("=== 透明仿生 AI 真实学习：质数判断 ===")
print()
print("特征（数论原理）：奇数核、base位数、mod base、收敛步数、奇偶")
print("学习：进化（突变 ±1 + 选择）")
print("透明：每代最佳权重可查、可回滚")
print()

random.seed(42)
train_n = list(range(2, 100))
test_n = list(range(100, 200))
X_train = [feats(n) for n in train_n]
y_train = [is_prime(n) for n in train_n]
X_test = [feats(n) for n in test_n]
y_test = [is_prime(n) for n in test_n]

def acc(weights, X, y):
    correct = sum(1 for f, label in zip(X, y)
                  if (sum(w*x for w, x in zip(weights, f)) > 0) == bool(label))
    return correct / len(y)

# 进化训练（透明：记录每代最佳）
pop = [[random.randint(-5, 5) for _ in range(5)] for _ in range(60)]
history = []  # 每代最佳（可回滚）
for gen in range(50):
    scored = sorted(pop, key=lambda w: -acc(w, X_train, y_train))
    best = scored[0]
    history.append((gen, best.copy(), acc(best, X_train, y_train)))
    top = scored[:10]
    pop = list(top)
    while len(pop) < 60:
        parent = random.choice(top)
        child = [p + random.choice([-1, 1]) for p in parent]
        pop.append(child)

best_w = history[-1][1]
train_acc = acc(best_w, X_train, y_train)
test_acc = acc(best_w, X_test, y_test)
prime_ratio = sum(y_test) / len(y_test)
base_rate = max(prime_ratio, 1 - prime_ratio)

print(f"进化 50 代：训练 {train_acc:.1%}，held-out 测试 {test_acc:.1%}")
print(f"测试集质数占比（多数类基线）：{base_rate:.1%}")
print(f"最佳权重（透明可查）：{best_w}")
print()
print("进化轨迹（每代最佳，可回滚）：")
for gen, w, a in history[::10]:
    print(f"  代{gen:>2}: 训练 {a:.1%}，权重 {w}")

print()
print("=== 结论 ===")
if test_acc > base_rate:
    print(f"测试 {test_acc:.1%} > 基线 {base_rate:.1%}：数论原理特征对质数判断有信号，进化学习有效！")
else:
    print(f"测试 {test_acc:.1%} ≈ 基线 {base_rate:.1%}：特征信号弱（诚实报告），需要换特征/任务")
print()
print("透明：每代权重可查（history），可回滚到任意一代。")
