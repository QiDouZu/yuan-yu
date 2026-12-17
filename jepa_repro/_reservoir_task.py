# 储层计算真实任务：冰雹特征分类（可测试）
from fractions import Fraction as F
import random

def collatz_features(n):
    """储层：从 n 提取冰雹路径特征"""
    m = n
    path_len = 0
    up_steps = 0      # 升维（奇→3n+1）
    down_steps = 0    # 降维（偶→÷2）
    v2_sum = 0
    while m != 1 and path_len < 200:
        if m % 2 == 0:
            down_steps += 1
            m = m // 2
        else:
            up_steps += 1
            x = 3*m+1
            v = 0
            while x % 2 == 0:
                x //= 2
                v += 1
            v2_sum += v
            m = x
        path_len += 1
    return {
        'path_len': path_len,
        'up': up_steps,          # 产热次数（升维）
        'down': down_steps,      # 散热次数（降维）
        'v2_sum': v2_sum,        # 总降维
        'mod4': n % 4,           # DNA 碱基
    }

print("=== 储层计算：冰雹特征 + 训练分类 ===")
print()
print("任务：用冰雹路径特征，分类 n mod 3（训练一个读出层）")
print()

# 生成数据
random.seed(42)
train_n = [n for n in range(3, 100, 2)]  # 奇数训练集
X_train = [collatz_features(n) for n in train_n]
y_train = [n % 3 for n in train_n]

# 读出层：简单规则（用特征做决策树式规则）
# 发现规律：mod4 和 v2 特征可能关联 mod3
def predict(feats):
    """读出层：用特征预测 mod 3"""
    # 简单规则（可替换为训练）：用 mod4 和路径长度
    score = feats['mod4'] + feats['up'] % 3 + feats['down'] % 3
    return score % 3

correct = sum(1 for x, y in zip(X_train, y_train) if predict(x) == y)
print(f"训练集（n=3..99 奇数，{len(train_n)} 个）：准确率 {correct}/{len(train_n)} = {correct/len(train_n):.1%}")

print()
# held-out 测试集
test_n = [n for n in range(101, 200, 2)]
X_test = [collatz_features(n) for n in test_n]
y_test = [n % 3 for n in test_n]
correct_t = sum(1 for x, y in zip(X_test, y_test) if predict(x) == y)
print(f"测试集（n=101..199 奇数，{len(test_n)} 个）：准确率 {correct_t}/{len(test_n)} = {correct_t/len(test_n):.1%}")

print()
print("=== 储层特征展示（几个例子）===")
print()
for n in [7, 27, 31, 85]:
    f = collatz_features(n)
    print(f"  n={n:>3}: 路径{f['path_len']:>3} 升维{f['up']:>3} 降维{f['down']:>3} v2和{f['v2_sum']:>3} mod4={f['mod4']}")

print()
print("=== 关键 ===")
print("储层（冰雹特征）是「固定」的（不需训练），读出层（规则）是「简单」的")
print("这对应储层计算：固定储层 + 简单读出")
print("特征（路径、升维/降维、v2、mod4）全部透明、可查、可追溯")
print()
print("=== 诚实说明 ===")
print("这个读出层是「手写规则」，不是「训练」的（还没做梯度/进化训练）")
print("下一步：用进化（突变+选择）训练读出层，看真实分类能力")
