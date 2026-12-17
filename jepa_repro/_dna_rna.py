# 纠正版：DNA 双螺旋（耦合）+ RNA 单链（单信息）
# DNA 互补配对 = 奇偶互补；螺旋耦合 = 底层奇数 ×4+1 螺旋上升

print("=== 纠正：DNA 双螺旋 vs RNA 单链 ===")
print()
print("RNA 单链 = 单信息（奇数，落单）")
print("DNA 双螺旋 = 双链互补配对（偶数，两两配对）")
print()

# DNA 互补配对：奇偶互补
def dna_pair(n):
    """DNA 双螺旋的互补配对：奇偶互补"""
    return (n + 1) if n % 2 == 1 else (n - 1)  # 奇配偶，偶配奇

print("=== DNA 双螺旋耦合（互补配对 = 奇偶互补）===")
print()
print("一条链 n，互补链 = 配对（奇偶互补）：")
for n in [1, 2, 3, 4, 5, 6]:
    pair = dna_pair(n)
    print(f"  链1: n={n}（{'奇' if n%2 else '偶'}） 互补链: n={pair}（{'奇' if pair%2 else '偶'}）")

print()
print("=== 螺旋耦合：底层奇数 ×4+1 螺旋上升 ===")
print()
print("DNA 双螺旋的螺旋上升 = 底层奇数链（跨点耦合）：")
print("  1 → 5 → 21 → 85 → 341 → ...（×4+1，螺旋上升）")
print()
print("每条螺旋 = 一条链，互补链 = 奇偶配对")

print()
print("=== 接入：DNA 双螺旋 + 冰雹耦合 + 透明 ===")
print()
print("偶数 n = 双链配对（DNA，完全耦合）→ ÷2（复制，解螺旋）")
print("奇数 n = 单链落单（RNA，单信息）→ 3n+1（转录，补配对成 DNA）")
print()
print("完整循环：")
print("  RNA（奇，单信息）→ 转录 3n+1 → DNA（偶，双螺旋）→ 复制 ÷2 → RNA/偶数")
print()
print("这对应分子生物学：")
print("  RNA 单链 → 逆转录/转录 → DNA 双螺旋 → 复制 → RNA")
print()

print("=== 数论 vs 分子生物学的完整对应 ===")
print()
print("RNA（单链，单信息）= 奇数（落单）")
print("DNA（双螺旋，互补）= 偶数（配对）")
print("转录（RNA→DNA）= 3n+1（奇→偶，补配对）")
print("复制（DNA 解螺旋）= ÷2（偶→减半）")
print("螺旋耦合 = ×4+1（底层奇数螺旋上升）")
print("互补配对 = 奇偶互补")
print()
print("=== 结论：DNA 螺旋耦合结构 = 数论的配对（耦合）===")
print("之前漏了 DNA 的双螺旋（互补配对），那是「耦合」的核心：")
print("  偶数 = 两条互补链配对（耦合），奇数 = 单链（未耦合）")
print("  冰雹的「配对=耦合」就是 DNA 双螺旋的数论形式")
