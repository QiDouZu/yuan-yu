# 玩冰雹：反向树 + 底层奇数的完整结构
from math import log2

def collatz(n):
    return n//2 if n%2==0 else 3*n+1

def predecessors(n):
    preds = [2*n]
    if n > 4 and n % 3 == 1 and ((n-1)//3) % 2 == 1:
        preds.append((n-1)//3)
    return preds

print("=== 反向冰雹树：从 1 反推（前几层）===")
print()
level = {1}
for depth in range(6):
    print(f"深度 {depth}: {sorted(level)}")
    nxt = set()
    for n in level:
        for p in predecessors(n):
            if p < 10000:
                nxt.add(p)
    level = nxt

print()
print("=== 底层奇数（3n+1=2^k）序列 ===")
print("n = (4^m - 1)/3，即 1, 5, 21, 85, 341, ...")
for m in range(1, 8):
    n = (4**m - 1) // 3
    k = 2*m
    print(f"  m={m}: n={n:>6}  3n+1 = {3*n+1:>8} = 2^{k}")

print()
print("=== 关键观察：奇数降维后落到哪个奇数（耦合关系）===")
print()
for n in [7, 11, 15, 17, 23, 25, 27, 31, 33, 39, 41, 43]:
    x = 3*n+1
    steps = 0
    while x % 2 == 0:
        x //= 2
        steps += 1
    rel = "降" if x < n else ("升" if x > n else "等")
    print(f"  n={n:>3}: 3n+1 → 除以2^{steps} → n后={x:>4}（{rel}，{steps}步）")

print()
print("=== 耦合视角的核心 ===")
print("偶数 n：耦合到 n/2（降维）")
print("奇数 n：耦合到 (3n+1)/2^v（升维×3+跳步，再降维）")
print("底层奇数 n：3n+1=2^k，直接耦合到 2 的幂（一步到底）")
print("冰雹猜想 = 这个耦合关系对一切 n 最终到 1")
