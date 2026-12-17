# -*- coding: utf-8 -*-
"""
transparent_bio_ai_learn4.py —— 真正的进化学习：从不会（权重全0）到会

初始权重全 0（预测恒 = 0 mod 3 = 0，对 mod3=0 的占 1/3，即 33%）
进化（突变 ±1 + 选择）从 0 学，看能否学到「digit 和 mod 3」规律。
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

random.seed(7)
train_n = list(range(1, 200))
test_n = list(range(200, 400))
X_train = [feats(n) for n in train_n]
y_train = [n % 3 for n in train_n]
X_test = [feats(n) for n in test_n]
y_test = [n % 3 for n in test_n]

def acc(weights, X, y):
    correct = sum(1 for f, label in zip(X, y)
                  if (sum(w*x for w, x in zip(weights, f)) % 3 + 3) % 3 == label)
    return correct / len(y)

# 初始权重全 0（不会，33%）
pop = [[0, 0] for _ in range(50)]
history = [(0, [0,0], acc([0,0], X_train, y_train))]

for gen in range(100):
    scored = sorted(pop, key=lambda w: -acc(w, X_train, y_train))
    best = scored[0]
    history.append((gen+1, best.copy(), acc(best, X_train, y_train)))
    top = scored[:8]
    pop = list(top)
    while len(pop) < 50:
        parent = random.choice(top)
        child = [p + random.choice([-1, 0, 1]) for p in parent]
        pop.append(child)

print("=== 真正的进化学习：从不会（权重全0）到会 ===")
print()
print("初始：权重 [0,0]，预测恒 mod3=0，准确率 = 33%（只会猜一类）")
print("进化：突变 ±1 + 选择，看能否学到 digit 和 mod 3 规律")
print()
for gen, w, a in history[::15]:
    print(f"  代{gen:>3}: 训练 {a:.1%}，权重 {w}")

best_w = history[-1][1]
train_acc = acc(best_w, X_train, y_train)
test_acc = acc(best_w, X_test, y_test)
print()
print(f"最终：训练 {train_acc:.1%}，测试 {test_acc:.1%}")
print(f"最佳权重：{best_w}（学到的规律）")
print()
print("=== 结论 ===")
first_best_gen = next(gen for gen, w, a in history if a > 0.9)
print(f"第 {first_best_gen} 代首次突破 90%（从 33% 学到 90%+）")
print(f"进化真的「从不会到会」：权重从 [0,0] 学到 {best_w}")
print(f"规律：w[0] ≡ 1 mod 3（取 digit 和），w[1] ≡ 0 mod 3（忽略位数）")
print("透明：每一代权重可查（history），可回滚到任意一代。")
