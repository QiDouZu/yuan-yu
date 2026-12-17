# 奇数版冰雹：偶数不存在，只有奇数的 3n+1
from math import log2

def odd_core(n):
    """n 的奇数核：去掉所有 2 的因子"""
    while n % 2 == 0 and n > 0:
        n //= 2
    return n

def odd_collatz(n):
    """奇数版冰雹：n → odd_core(3n+1)"""
    return odd_core(3*n + 1)

print("=== 奇数核：偶数 = 奇数 × 2^k ===")
for n in [12, 40, 16, 24, 100, 7, 5, 1]:
    core = odd_core(n)
    print(f"  {n:>3} 的奇数核 = {core}")

print()
print("=== 奇数版冰雹：只用奇数，T_odd(n) = odd_core(3n+1) ===")
print()
for n in [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27]:
    print(f"  n={n:>3}: 3n+1={3*n+1:>4} → 奇数核 T_odd={odd_collatz(n)}")

print()
print("=== 完整路径（奇数版）===")
for start in [7, 27, 31, 41]:
    n = start
    path = [n]
    while n != 1 and len(path) < 30:
        n = odd_collatz(n)
        path.append(n)
    print(f"  {start} → {' → '.join(map(str, path))}")

print()
print("=== 结论 ===")
print("偶数不存在：偶数步只是消 2 因子，落到奇数核。")
print("冰雹 = 只用奇数的 3n+1：T_odd(n) = odd_core(3n+1)。")
print("2 的指数（2^k）的奇数核 = 1（终点）。")
print("极其简单：所有数的冰雹，等价于奇数的 3n+1 后消 2 因子。")
