# 探索：全耦合内切球（等距点=正多面体）+ 面切 + 冰雹
from math import log2

def collatz(n):
    return n//2 if n%2==0 else 3*n+1

def odd_core(n):
    while n % 2 == 0 and n > 0:
        n //= 2
    return n

print("=== 三维正多面体（柏拉图立体）：点间距离一致 = 全耦合 ===")
print()
polyhedra = [
    ("正四面体", 4, 4, 4),   # (名, 顶点V, 面F, 边E)
    ("正六面体", 8, 6, 12),
    ("正八面体", 6, 8, 12),
    ("正十二面体", 20, 12, 30),
    ("正二十面体", 12, 20, 30),
]
print("顶点数 V、面数 F、边数 E 满足欧拉公式 V - E + F = 2")
for name, V, F, E in polyhedra:
    euler = V - E + F
    print(f"  {name}: V={V}, F={F}, E={E}, 欧拉 V-E+F={euler}")

print()
print("=== 顶点数的冰雹（奇数核）===")
for name, V, F, E in polyhedra:
    print(f"  {name} V={V}: 奇偶={'偶' if V%2==0 else '奇'}, 奇数核={odd_core(V)}")

print()
print("=== 面切 = 二维切分，DEC 的 ∂ ===")
print()
print("面切球 → 截面是圆（1-cell），圆没有边界（∂²=0）")
print("这对应 DEC：∂²=0（边界再取边界=空）")
print()

print("=== 高维正单纯形（n 个点两两等距，全耦合）===")
print()
print("n 个点两两等距（全耦合）需要 n-1 维空间：")
print("  2 点 = 1 维线（线段，等距）")
print("  3 点 = 2 维面（正三角形，等距）")
print("  4 点 = 3 维体（正四面体，等距）")
print("  n 点 = n-1 维正单纯形")
print()
print("所以「数字 n = n 个全耦合点」= n-1 维正单纯形")
print("「压缩到三维」= 高维正单纯形投影到三维（一类错误）")

print()
print("=== 关键连接：全耦合（等距）vs 冰雹（奇偶）===")
print()
print("偶数 n：n 个点可两两配对（成 n/2 对，每对等距=耦合）")
print("奇数 n：有 1 个落单（不能全配对，非全耦合）")
print("「全耦合」= 完全配对（偶数）")
print("「有落单」= 非全耦合（奇数，要 +1 补配对）")
print()
print("所以冰雹 = 从「非全耦合（奇）」补到「全耦合（偶，能÷2）」的过程")
print("= 耦合（同频）的补全过程")
