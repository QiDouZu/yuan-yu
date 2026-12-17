# 数论神经元的多维网络：冰雹反向树（每个数多个前驱）
from collections import defaultdict

def predecessors(n):
    """n 的前驱：偶前驱 2n，奇前驱 (n-1)/3（若存在且奇）"""
    preds = [2*n]
    if n % 3 == 1 and ((n-1)//3) % 2 == 1 and (n-1)//3 > 1:
        preds.append((n-1)//3)
    return preds

print("=== 冰雹反向树 = 多维耦合网络 ===")
print()
print("每个数 n 的前驱（谁耦合到 n）：")
print("  偶前驱：2n（必存在）")
print("  奇前驱：(n-1)/3（n≡1 mod 3 且 (n-1)/3 奇）")
print()

# 反向树：从 1 反推，记录每个节点的前驱数（入度）
print("=== 反向树的分支结构（前几层）===")
level = {1}
for depth in range(5):
    nodes = sorted(level)
    print(f"  深度 {depth}: {len(nodes)} 个节点 {nodes[:8]}{'...' if len(nodes)>8 else ''}")
    nxt = set()
    for n in level:
        for p in predecessors(n):
            if p < 2000:
                nxt.add(p)
    level = nxt

print()
print("=== 关键：反向树是「多维」（二叉树），不是「一维链」===")
print()
print("每个数最多 2 个前驱（偶 + 奇），构成二叉树")
print("这对应生物网络的「多维连接」（一个神经元连多个）")
print()

# 看具体节点的前驱（耦合）
print("=== 具体节点的耦合（前驱）===")
for n in [1, 4, 5, 10, 16, 22, 40]:
    print(f"  数 {n:>3} 的前驱：{predecessors(n)}")

print()
print("=== 涌现观察：反向树的「汇聚」和「分叉」===")
print()
print("汇聚：多个数耦合到同一个数（如 1 的前驱是 2；4 的前驱是 8 和 1）")
print("分叉：一个数有多个前驱（偶 + 奇），分叉出去")
print()
print("这像生物神经网络：")
print("  汇聚 = 多个突触连到同一神经元（空间整合）")
print("  分叉 = 一个神经元连到多个（发散）")
print()
print("=== 结论 ===")
print("冰雹反向树（多维二叉树）能模拟生物网络的「汇聚/分叉」结构")
print("比底层奇数链（一维）更接近生物网络")
print("下一步：用反向树作数论神经元网络，看涌现（同步、振荡、模式）")
