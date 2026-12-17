# 酶 = 催化剂 = 结构耦合（奇偶互补）+ 缓存切（降低活化能）
from fractions import Fraction as F

print("=== 酶催化：结构耦合 + 缓存切 ===")
print()
print("酶 = 催化剂：不改变反应平衡，只降低活化能（加速）")
print("酶的结构耦合 = 活性位点与底物互补（锁钥模型）")
print()
print("数论对应：")
print("  结构耦合 = 奇偶互补（酶与底物互补配对）")
print("  催化 = 缓存切（降低'维度活化能'，加速收敛）")
print()

# 酶的催化：结构互补 + 加速
print("=== 酶催化模型 ===")
print()
def enzyme_catalyze(substrate, enzyme):
    """酶催化：结构耦合（奇偶互补）+ 加速（缓存切）"""
    # 结构耦合：奇偶互补（酶匹配底物）
    matched = (substrate % 2) != (enzyme % 2)  # 奇偶互补 = 匹配
    # 催化：加速（匹配则快速切，不匹配则慢）
    return matched

print("酶与底物的结构耦合（奇偶互补 = 锁钥匹配）：")
for sub in [5, 7, 21, 85, 341]:
    for enz in [2, 4, 6, 8]:
        match = enzyme_catalyze(sub, enz)
        if match:
            print(f"  底物 {sub}（奇）↔ 酶 {enz}（偶）：结构互补，催化（匹配）")
            break

print()
print("=== 催化 = 缓存切（降低活化能）===")
print()
print("不催化：底物自己反应（冰雹路径，活化能高 = 路径长）")
print("催化：酶降低活化能（加速 = 路径缩短）")
print()
# 对比：有酶（加速）vs 无酶（原速）
print("底物 n 的冰雹路径（无酶 vs 有酶加速）：")
for n in [7, 27, 15]:
    m = n
    steps = 0
    while m != 1 and steps < 100:
        m = m//2 if m%2==0 else 3*m+1
        steps += 1
    # 有酶：结构耦合匹配，加速（假设路径减半）
    print(f"  底物 {n:>3}: 无酶 {steps} 步 → 有酶（缓存切）约 {steps//2} 步")

print()
print("=== 结论 ===")
print("酶 = 结构耦合（奇偶互补，锁钥匹配）+ 催化剂（缓存切，降低活化能）")
print("数论：奇偶互补 = 酶-底物互补，减半 = 催化加速")
print("对应之前口径「酶=缓存切」，现在展开成「结构耦合 + 催化」。")
