# 探索：冰雹的「上/下层」分层解法
from math import log2

def odd_core(n):
    while n % 2 == 0 and n > 0:
        n //= 2
    return n

def odd_collatz(n):
    return odd_core(3*n + 1)

print("=== 奇数 n 的上/下层（由 n mod 4 决定）===")
print()
print("n ≡ 1 (mod 4)：3n+1 被 4 整除，(3n+1)/2 偶 → 继续÷2 → 下层（更小）")
print("n ≡ 3 (mod 4)：3n+1 只被 2 整除，(3n+1)/2 奇 → 上层（更大）")
print()

print("=== 上层奇数（n≡3 mod 4）升维后的命运 ===")
print()
print("n=4k+3：3n+1=12k+10，÷2 得 6k+5")
print("6k+5 mod 4 = (2k+1) mod 4（取决于 k 的奇偶）")
print()
# 验证：n≡3 mod 4 的奇数，升维后 (3n+1)/2 的 mod 4
print("例子（n ≡ 3 mod 4，升维后 (3n+1)/2 的奇偶和 mod 4）：")
for n in [3, 7, 11, 15, 19, 23, 27, 31]:
    x = (3*n+1)//2
    print(f"  n={n:>3} (mod4={n%4}): (3n+1)/2={x:>4} (mod4={x%4}, 奇偶={'奇' if x%2 else '偶'})")

print()
print("=== 上层升维后，是否落到底层（3n+1=2^k）？===")
print()
for n in [3, 7, 11, 15, 19, 23, 27, 31, 85, 341]:
    x = 3*n+1
    k = 0
    t = x
    while t % 2 == 0:
        t //= 2
        k += 1
    is_pow2 = (t == 1)
    print(f"  n={n:>4}: 3n+1={x:>5}, 2-adic v2={k}, 奇数核={t}, 是否底层(2的幂)={'是' if is_pow2 else '否'}")

print()
print("=== 分层解法 ===")
print("下层（n≡1 mod4）：降维到更小，归纳收敛")
print("上层（n≡3 mod4）：升维到 (3n+1)/2，继续试探")
print("  上层升维后，若落到底层（3n+1=2^k）→ 到 1")
print("  否则继续（可能又升又降）")
print()
print("关键：上层奇数的「升维链」，最终是否必然撞到底层（2 的幂）？")
print("这就是「上层收敛？」——冰雹猜想的最后一步")
