# 尝试：数论形式 → 离散仿生模型（数论神经元）
# 奇偶=放电/静息，±1=阈值，2^k=突触权重，×4+1=跨点耦合（突触连接）

def odd_core(n):
    while n % 2 == 0 and n > 0:
        n //= 2
    return n

print("=== 数论神经元：状态 = 整数 n，放电 = 奇偶，更新 = 冰雹 ===")
print()
print("规则：")
print("  奇 n = 放电（fire），下一步 3n+1（跨点耦合）")
print("  偶 n = 静息（rest），下一步 n/2（减半，突触衰减 2^k）")
print()

# 模拟一个数论神经元的放电序列
def neuron_fire(start, max_steps=40):
    n = start
    spikes = []
    for _ in range(max_steps):
        spikes.append(1 if n % 2 == 1 else 0)  # 奇=放电1，偶=静息0
        if n == 1:
            break
        n = n//2 if n % 2 == 0 else 3*n+1
    return spikes

print("=== 数论神经元的放电序列（1=放电，0=静息）===")
print()
for start in [7, 27, 31, 5, 21]:
    spikes = neuron_fire(start)
    s = ''.join(map(str, spikes))
    print(f"  n={start:>3}: {s}... (长度 {len(spikes)})")

print()
print("=== 跨点耦合 = 突触连接：底层奇数链 1→5→21→85 ===")
print()
print("底层奇数（3n+1=2^k）通过 ×4+1 连成链：")
for m in range(1, 5):
    n = (4**m - 1)//3
    k = 2*m
    print(f"  神经元 {n} --(×4+1)→ 神经元 {(4**(m+1)-1)//3}，放电到 2^{k}")

print()
print("=== 仿生对照 ===")
print()
print("数论神经元    生物神经元")
print("奇=放电(1)   = 动作电位放电")
print("偶=静息(0)   = 静息电位")
print("3n+1 跨点耦合 = 突触连接（跨神经元）")
print("n/2 减半     = 突触权重衰减（2^k）")
print("落底层 2^k   = 神经元汇聚到放电中心")
print()

print("=== 关键：数论神经元是「离散、跳跃、不规则」的 ===")
print()
print("放电序列（1/0）是不规则的（冰雹路径不规则），")
print("正好模拟生物神经元的「不规则放电」")
print("这比之前的 LIF（规则放电）更仿生")
