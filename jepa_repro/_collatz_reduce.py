# 冰雹的归约结构：从 1 反推，覆盖所有数
def odd_core(n):
    while n % 2 == 0 and n > 0:
        n //= 2
    return n

def odd_collatz(n):
    return odd_core(3*n + 1)

# 反向：n 的前驱（谁落到 n）
def pre_odd_collatz(n):
    """奇数版冰雹的反向前驱：谁一步到 n"""
    preds = []
    # 偶前驱：m×2^k 的核是 n，即 m = n（n 奇数）时，n×2^k 都落到 n
    # 奇前驱：m 奇，odd_core(3m+1) = n
    m = 1
    while True:
        x = 3*m + 1
        if odd_core(x) == n and m % 2 == 1:
            preds.append(m)
        m += 2
        if m > 20000:
            break
    return preds

print("=== 冰雹归约树：从 1 反推（奇数版，前几层）===")
print()
level = {1}
seen = set()
for depth in range(8):
    odd_in_level = sorted(n for n in level if n % 2 == 1)
    print(f"深度 {depth}: {odd_in_level}")
    nxt = set()
    for n in level:
        if n % 2 == 1:
            for m in pre_odd_collatz(n):
                if m < 1000:
                    nxt.add(m)
    level = nxt

print()
print("=== 直接验证：奇数 n 的奇数核归约 ===")
print()
print("1 → 1, 2 → 1, 3 → 3, 4 → 1（奇数核映射）")
print("奇数版：3 → 5 → 1，5 → 1，7 → 11 → 17 → 13 → 5 → 1")
print()
print("=== 归约结构的核心 ===")
print("偶数 n=m×2^k：n 到 1 ⟺ m 到 1（减半落到奇数核）")
print("奇数 n：n 到 1 ⟺ odd_core(3n+1) 到 1（3n+1 后消 2 因子）")
print("冰雹猜想 = 这个归约树从 1 出发覆盖一切奇数")
