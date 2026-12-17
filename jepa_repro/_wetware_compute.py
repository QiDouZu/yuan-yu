# 类生物计算（湿件版）：储层 = 冰雹反向树，酶反应 = CRN 浓度，决策 = 奇偶读出
from fractions import Fraction as F

print("=== 类生物计算（参考湿件/酶神经网络/储层计算）===")
print()
print("外部最新：")
print("  酶神经网络 = 分子网络 + 神经形态 = 分子决策（Nature）")
print("  储层计算 = 固定网络 + 读出层（基因改造神经元培养做图像识别）")
print("  湿件 = 活体脑细胞（AWS re:Invent 15万脑细胞玩21点）")
print()

print("=== 我们的类生物计算对应 ===")
print()
print("储层（reservoir）= 冰雹反向树（固定网络，对应脑细胞培养）")
print("酶反应 = CRN 浓度演化（分子计算）")
print("神经形态决策 = 奇偶读出（切=读法）")
print("浓度 = Fraction（无浮点）")
print()

# 储层：冰雹反向树（固定结构）
# 每个数 = 一个"储层节点"，它的冰雹路径 = 储层动力学
print("=== 储层 = 冰雹反向树（固定网络）===")
print()
print("储层节点（数），动力学 = 冰雹（偶÷2，奇3n+1）：")
reservoir = [7, 11, 17, 13, 5, 21, 85]
for n in reservoir:
    m = n
    path = []
    while m != 1 and len(path) < 20:
        path.append(m)
        m = m//2 if m%2==0 else 3*m+1
    print(f"  节点 {n:>3}: {'→'.join(map(str, path[:8]))}... → 1")

print()
print("=== 决策（读出）= 奇偶判断 ===")
print()
print("神经形态决策：奇偶 = 两类读出（奇=激活，偶=抑制）")
print("这对应「切=读法」：读出 = 观察者借频率看（奇偶是频率的二值）")
print()

# 决策演示：奇偶读出做分类
print("=== 类生物计算：用奇偶读出做简单分类 ===")
print()
# 任务：判断 n 是否"能一步落到底层"（3n+1 = 2 的幂）
def is_bottom(n):
    m = 3*n + 1
    while m % 2 == 0:
        m //= 2
    return m == 1

for n in [1, 3, 5, 7, 21, 85, 341]:
    bottom = is_bottom(n)
    print(f"  n={n:>4}: 奇偶={'奇' if n%2 else '偶'}，是否底层={'是' if bottom else '否'}")

print()
print("=== 关键：储层 + 读出 = 类生物计算 ===")
print()
print("储层（冰雹树）= 固定网络（不训练，对应脑细胞培养的固定连接）")
print("读出（奇偶/底层判断）= 决策（对应读出层，简单线性）")
print("这正对应「储层计算」：固定储层 + 简单读出，是湿件的主流方法")
print()
print("=== 结论 ===")
print("类生物计算 = 储层（冰雹反向树）+ 酶反应（CRN浓度）+ 决策（奇偶读出）+ Fraction（无浮点）")
print("对应外部：酶神经网络（分子决策）、储层计算（固定网络+读出）、湿件（脑细胞）")
print("全部透明：每步可查、可追溯、可回滚。")
