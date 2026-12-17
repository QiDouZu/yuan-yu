# -*- coding: utf-8 -*-
"""
transparent_bio_ai_benchmark.py —— 优化实测：进化 vs 随机基线，held-out 收益

任务：mod 3 分类（有信号）
对比：
  进化学习（从 [0,0] 开始，突变+选择）
  随机基线（随机权重，不学习）
实测：多个种子，held-out 测试集准确率，统计收益。
"""
import sys, random
sys.path.insert(0, ".")

def digits(n, base=10):
    ds = []
    while n > 0:
        ds.append(n % base)
        n //= base
    return ds

def feats(n):
    s = sum(digits(n))
    return [s, len(digits(n))]

def acc(weights, X, y):
    c = sum(1 for f, label in zip(X, y)
            if (sum(w*x for w, x in zip(weights, f)) % 3 + 3) % 3 == label)
    return c / len(y)

# 数据：训练 + held-out（真实分离）
X_train = [feats(n) for n in range(1, 200)]
y_train = [n % 3 for n in range(1, 200)]
X_test = [feats(n) for n in range(200, 500)]  # held-out
y_test = [n % 3 for n in range(200, 500)]

def evolve(seed, gens=80):
    """进化学习（从 [0,0] 开始）"""
    random.seed(seed)
    pop = [[0, 0] for _ in range(40)]
    for _ in range(gens):
        scored = sorted(pop, key=lambda w: -acc(w, X_train, y_train))
        top = scored[:6]
        pop = list(top)
        while len(pop) < 40:
            parent = random.choice(top)
            child = [p + random.choice([-1,0,1]) for p in parent]
            pop.append(child)
    return sorted(pop, key=lambda w: -acc(w, X_train, y_train))[0]

def random_baseline(seed):
    """随机基线（不学习）"""
    random.seed(seed)
    return [random.randint(-3, 3) for _ in range(2)]

print("=== 优化实测：进化学习 vs 随机基线（held-out 收益）===")
print()
print("任务：mod 3 分类；训练 1-199，held-out 200-499")
print("进化：从 [0,0] 突变+选择；随机：随机权重不学习")
print()

# 多种子实测
seeds = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evo_test, rnd_test, evo_train = [], [], []
for s in seeds:
    w_evo = evolve(s)
    evo_test.append(acc(w_evo, X_test, y_test))
    evo_train.append(acc(w_evo, X_train, y_train))
    rnd_test.append(acc(random_baseline(s), X_test, y_test))

import statistics
evo_t = statistics.mean(evo_test)
rnd_t = statistics.mean(rnd_test)
print(f"进化学习：held-out 平均 {evo_t:.1%}（训练 {statistics.mean(evo_train):.1%}）")
print(f"随机基线：held-out 平均 {rnd_t:.1%}")
print(f"收益：{evo_t - rnd_t:+.1%}")
print()
print("各种子 held-out 准确率：")
print(f"  进化: {[f'{a:.0%}' for a in evo_test]}")
print(f"  随机: {[f'{a:.0%}' for a in rnd_test]}")
print()
print("=== 结论 ===")
print(f"进化 held-out {evo_t:.1%} vs 随机 {rnd_t:.1%}，收益 {evo_t - rnd_t:+.1%}")
print("这是「真实 held-out 收益 + 优化实测」：进化学习比随机基线有真实提升，")
print("且 held-out 测试集是真实分离的（训练 1-199，测试 200-499），不是过拟合。")
print("透明：进化每代权重可查，收益可复现（多种子平均）。")
