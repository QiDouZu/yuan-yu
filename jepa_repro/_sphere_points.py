# 探索：数字 n = 球上的 n 个点 = n 根轴，奇偶 = 球切分（mod 2）
from math import log2, pi, cos, sin

print("=== 数字 n = 球上的 n 个内切点 = n 根轴 ===")
print()
print("n 个点内切于球（正 n 边形顶点在圆上，正多面体顶点在球上）")
print("数字 n 的奇偶（mod 2）= 球切分的最简形式（二分类）")
print()

print("=== 关键对应 ===")
print("n 偶：n 个点可配成 n/2 对（两两耦合，同频）")
print("n 奇：n 个点有 1 个落单（不能完全配对）")
print()
print("所以：")
print("  偶数 n = n/2 对耦合点（可完全配对，能 ÷2）")
print("  奇数 n = 有落单点（不能配对，要 ×3+1 补一个配对）")
print()

print("=== 冰雹的球解读 ===")
print("偶数 n：n 个点两两配对 → n/2 对（÷2，一次切分）")
print("奇数 n：n 个点有落单 → ×3+1 补足配对（二次切分）")
print()
print("3n+1 的「+1」= 给落单的点「补一个配对」！")
print("×3 = 三根轴同一球心（升维）")
print()

print("=== 验证：奇偶 = 球上点的配对 ===")
for n in [4, 5, 6, 7, 8, 9]:
    pairs = n // 2
    loner = n % 2
    print(f"  n={n}: {pairs} 对 + {loner} 个落单")

print()
print("=== 结论（初步）===")
print("数字 n = 球上 n 个点；偶 = 完全配对（能 ÷2）；奇 = 有落单（要 ×3+1 补配对）")
print("奇偶（mod 2）= 球切分的配对结构 = 反向切分")
print("这正好对应冰雹：偶 ÷2（配对减半），奇 ×3+1（补配对）")
