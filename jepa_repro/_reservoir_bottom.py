# 储层计算：换任务——判断 n 是否底层（3n+1=2^k），这个和冰雹直接相关
import random

def is_bottom(n):
    m = 3*n + 1
    while m % 2 == 0:
        m //= 2
    return 1 if m == 1 else 0

def collatz_features(n):
    m = n
    path_len = up_steps = down_steps = 0
    v2_first = 0
    x = 3*n + 1
    while x % 2 == 0:
        x //= 2
        v2_first += 1
    while m != 1 and path_len < 200:
        if m % 2 == 0:
            down_steps += 1
            m = m // 2
        else:
            up_steps += 1
            m = 3*m + 1
        path_len += 1
    return [path_len, up_steps, down_steps, v2_first, n % 4]

print("=== 储层计算：判断 n 是否底层（3n+1=2^k）===")
print()
print("特征：路径长度、升维、降维、v2(3n+1)、mod4")
print("任务：二分类（是否底层）")
print()

random.seed(42)
train_n = list(range(1, 200, 2))
test_n = list(range(201, 500, 2))
X_train = [collatz_features(n) for n in train_n]
y_train = [is_bottom(n) for n in train_n]
X_test = [collatz_features(n) for n in test_n]
y_test = [is_bottom(n) for n in test_n]

def accuracy(weights, X, y):
    correct = 0
    for feats, label in zip(X, y):
        score = sum(w*f for w, f in zip(weights, feats))
        pred = 1 if score > 0 else 0
        if pred == label:
            correct += 1
    return correct / len(y)

# 进化训练
pop_size = 50
weights_pop = [[random.randint(-3, 3) for _ in range(5)] for _ in range(pop_size)]
for gen in range(40):
    scored = [(w, accuracy(w, X_train, y_train)) for w in weights_pop]
    scored.sort(key=lambda x: -x[1])
    best_w, best_acc = scored[0]
    top = [w for w, _ in scored[:10]]
    weights_pop = list(top)
    while len(weights_pop) < pop_size:
        parent = random.choice(top)
        child = [p + random.choice([-1, 1]) for p in parent]
        weights_pop.append(child)

train_acc = accuracy(best_w, X_train, y_train)
test_acc = accuracy(best_w, X_test, y_test)
print(f"进化 40 代：训练 {train_acc:.1%}，测试 {test_acc:.1%}")
print(f"最佳权重：{best_w}")
print()
# 底层占比（基线）
base = sum(y_test) / len(y_test)
print(f"测试集底层占比（多数类基线）：{max(base, 1-base):.1%}")
print()
print("=== 结论 ===")
if test_acc > max(base, 1-base):
    print(f"测试 {test_acc:.1%} > 基线 {max(base,1-base):.1%}：储层特征对「底层判断」有信号！")
else:
    print(f"测试 {test_acc:.1%} ≈ 基线 {max(base,1-base):.1%}：特征信号弱，需要更好的特征/读出层")
print()
print("关键：这个框架是可测试的（训练+held-out+进化），能测出特征有没有信号")
