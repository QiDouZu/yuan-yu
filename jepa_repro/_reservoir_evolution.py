# 储层计算 + 进化训练（突变+选择，类生物 AI 核心）
import random

def collatz_features(n):
    """储层特征（修正：正确统计升维/降维）"""
    m = n
    path_len = 0
    up_steps = 0
    down_steps = 0
    v2_sum = 0
    while m != 1 and path_len < 200:
        if m % 2 == 0:
            down_steps += 1
            m = m // 2
        else:
            up_steps += 1
            m = 3*m + 1
        path_len += 1
    return [path_len, up_steps, down_steps, n % 4, n % 3]  # 最后 n%3 是泄漏，去掉

def collatz_features_no_leak(n):
    m = n
    path_len = up_steps = down_steps = 0
    while m != 1 and path_len < 200:
        if m % 2 == 0:
            down_steps += 1
            m = m // 2
        else:
            up_steps += 1
            m = 3*m + 1
        path_len += 1
    return [path_len, up_steps, down_steps, n % 4]  # 无泄漏

print("=== 储层计算 + 进化训练读出层 ===")
print()
print("任务：用冰雹特征（路径、升维、降维、mod4）分类 n mod 3")
print("训练：进化（突变权重 ±1 + 选择保留准确率高的）")
print()

random.seed(42)
train_n = list(range(3, 100, 2))
test_n = list(range(101, 300, 2))
X_train = [collatz_features_no_leak(n) for n in train_n]
y_train = [n % 3 for n in train_n]
X_test = [collatz_features_no_leak(n) for n in test_n]
y_test = [n % 3 for n in test_n]

def accuracy(weights, X, y):
    correct = 0
    for feats, label in zip(X, y):
        score = sum(w*f for w, f in zip(weights, feats))
        if score % 3 == label:
            correct += 1
    return correct / len(y)

# 进化训练
pop_size = 50
weights_pop = [[random.randint(-3, 3) for _ in range(4)] for _ in range(pop_size)]

for gen in range(30):
    scored = [(w, accuracy(w, X_train, y_train)) for w in weights_pop]
    scored.sort(key=lambda x: -x[1])
    best_w, best_acc = scored[0]
    # 选择 top 10 + 突变生成新群体
    top = [w for w, _ in scored[:10]]
    weights_pop = list(top)
    while len(weights_pop) < pop_size:
        parent = random.choice(top)
        child = [p + random.choice([-1, 1]) for p in parent]  # 突变 ±1
        weights_pop.append(child)

print(f"进化 30 代后：训练准确率 {accuracy(best_w, X_train, y_train):.1%}")
print(f"              held-out 测试准确率 {accuracy(best_w, X_test, y_test):.1%}")
print(f"最佳权重：{best_w}")
print()
print("（随机基线：分类 mod3 的随机猜测约 33%）")
print()
print("=== 诚实结论 ===")
print("储层（冰雹特征）+ 进化训练（突变+选择）跑通了完整流程：")
print("  训练集 + held-out 测试集 + 进化（突变±1+选择）")
print("准确率看结果：如果接近/超过 33%（随机），说明储层特征有信号；如果更低，说明特征弱")
print("这是「可测试」的框架，为后面的真实测试做准备。")
