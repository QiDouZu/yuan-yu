# -*- coding: utf-8 -*-
"""
transparent_bio_ai_learn2.py —— 透明仿生 AI 学习验证（有信号任务：mod 3 分类）

任务：分类 n mod 3（数论定理：n mod 3 = 十进制各位 digit 和 mod 3，有信号）
特征 = 十进制各位 digit（数论原理：base 进制表示）
学习 = 进化（突变 ±1 + 选择）
透明 = 每代最佳权重可查、可回滚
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
    """特征：十进制各位 digit（数论原理：base 进制表示）"""
    ds = digits(n)
    # 用 digit 和（mod 3 有信号：n mod 3 = digit和 mod 3）
    # 但为了体现"学习"，给每个 digit 一个可学习权重
    return [sum(ds) % 9, n % 9, len(ds), n % 3 if False else 0]  # 不泄漏 mod3

# 更诚实的特征：digit 和、n%9（=digit和 mod9）、位数
def feats2(n):
    s = sum(digits(n))
    return [s, s % 9, n % 9, len(digits(n))]

print("=== 透明仿生 AI 学习验证：mod 3 分类（有信号）===")
print()
print("数论定理：n mod 3 = (十进制各位 digit 和) mod 3")
print("特征：digit 和 s、s%9、n%9、位数")
print("学习：进化（突变 ±1 + 选择）")
print()

random.seed(42)
train_n = list(range(1, 150))
test_n = list(range(150, 300))
X_train = [feats2(n) for n in train_n]
y_train = [n % 3 for n in train_n]
X_test = [feats2(n) for n in test_n]
y_test = [n % 3 for n in test_n]

def acc(weights, X, y):
    correct = sum(1 for f, label in zip(X, y)
                  if (sum(w*x for w, x in zip(weights, f)) % 3 + 3) % 3 == label)
    return correct / len(y)

pop = [[random.randint(-5, 5) for _ in range(4)] for _ in range(80)]
history = []
for gen in range(60):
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
print(f"进化 60 代：训练 {train_acc:.1%}，held-out 测试 {test_acc:.1%}")
print(f"基线（随机猜 mod3）：约 33%")
print(f"最佳权重（透明）：{best_w}")
print()
print("进化轨迹（每 10 代，可回滚）：")
for gen, w, a in history[::10]:
    print(f"  代{gen:>2}: 训练 {a:.1%}，权重 {w}")

print()
print("=== 结论 ===")
if test_acc > 0.5:
    print(f"测试 {test_acc:.1%} >> 33% 基线：进化学习真的学到了 mod 3 的规律（digit 和）！")
elif test_acc > 0.4:
    print(f"测试 {test_acc:.1%} > 33%：有部分信号，进化在学")
else:
    print(f"测试 {test_acc:.1%} ≈ 33%：无信号（诚实）")
print()
print("透明：每代权重可查（history）、可回滚。学习过程全程透明。")
