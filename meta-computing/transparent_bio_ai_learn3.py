# -*- coding: utf-8 -*-
"""
transparent_bio_ai_learn3.py —— 诚实版：去掉泄漏，验证进化真能学到 mod 3

任务：分类 n mod 3（数论定理：n mod 3 = digit和 mod 3）
特征（无泄漏）：digit 和 s、位数 len（不含 n%9，不含 mod3）
学习：进化
关键：进化需学到「取 digit 和，然后 mod 3」这个规律（权重学成 [1,0,...] 或 [3,0,...]）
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
    return [s, len(digits(n))]  # 无泄漏：digit 和 + 位数

print("=== 诚实版：mod 3 分类（无泄漏特征）===")
print()
print("特征：digit 和 s、位数（无 n%9，无 mod3 泄漏）")
print("数论定理：n mod 3 = s mod 3，进化需学到「取 s，mod 3」")
print()

random.seed(42)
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

pop = [[random.randint(-5, 5) for _ in range(2)] for _ in range(80)]
history = []
for gen in range(80):
    scored = sorted(pop, key=lambda w: -acc(w, X_train, y_train))
    best = scored[0]
    history.append((gen, best.copy(), acc(best, X_train, y_train)))
    top = scored[:10]
    pop = list(top)
    while len(pop) < 80:
        parent = random.choice(top)
        child = [p + random.choice([-1, 1]) for p in parent]
        pop.append(child)

best_w = history[-1][1]
train_acc = acc(best_w, X_train, y_train)
test_acc = acc(best_w, X_test, y_test)
print(f"进化 80 代：训练 {train_acc:.1%}，测试 {test_acc:.1%}")
print(f"基线（随机猜）：约 33%")
print(f"最佳权重（透明）：{best_w}")
print()
print("进化轨迹（每 15 代）：")
for gen, w, a in history[::15]:
    print(f"  代{gen:>2}: 训练 {a:.1%}，权重 {w}")

print()
print("=== 结论 ===")
if test_acc > 0.6:
    print(f"测试 {test_acc:.1%} >> 33%：进化真的学到了「digit 和 mod 3」规律（无泄漏）！")
elif test_acc > 0.4:
    print(f"测试 {test_acc:.1%} > 33%：进化在学，有部分信号")
else:
    print(f"测试 {test_acc:.1%} ≈ 33%：没学到（诚实，可能权重需学成非零但 mod 3 需精确）")
print()
print(f"最佳权重 {best_w}：若 w[0]=1 或 4（≡1 mod3），w[1]=0，则 sum=digit和，mod3 正确")
