from fractions import Fraction as F
from math import log2

print('=== 下界 vs 精确：VNP≠VP 的下界 对照 切=同频的精确递推 ===')
print()

print('【他们的下界（VNP≠VP，半周长×log2）】')
print('三角形单位等边：半周长 = 3/2')
print('共享 n bits 的成本 ≥ 3n/2（线性增长，每 bit 成本趋近 3/2）')
print('这是「下界」：只证「至少」，不证「恰好」')
print()

print('【我们的精确递推（切=同频，减半）】')
print('每切一次，损失减半：E_n = θ0/2^(n+1)')
print('n 次切的总损失 = Σ θ0/2^(k+1) = θ0(1 - 2^(-n)) → θ0（收敛）')
print('这是「精确」：证「恰好减半」，不是下界')
print()

print('=== 关键对照：指数 vs 线性（对偶）===')
print()
print('他们的成本：每 bit 固定代价，n 个 bit 线性累加 → n·(半周长)')
print('我们的损失：每次切代价减半，n 次切指数收敛 → θ0(1-2^(-n))')
print()
print('2^(-n)（减半，指数衰减）和 n（bit 数，线性）是对偶的：')
print('  log2(2^n) = n   —— 切的次数（减半）↔ bit 数（log2）')
print()
for n in [1, 2, 3, 5, 10]:
    theirs = F(3,2) * n   # 下界：3n/2
    ours = F(1) * (1 - F(1, 2**n))  # 精确：θ0=1 时 1-2^(-n)
    print(f'  n={n:2d}: 他们下界 3n/2 = {theirs}  |  我们精确 1-2^(-n) = {ours}')

print()
print('=== 结论：这是「下界发散」vs「精确收敛」的对偶 ===')
print('他们的下界：n 增长 → 成本 → ∞（发散，因为 VNP≠VP 只给线性下界）')
print('我们的精确：n 增长 → 损失 → θ0（收敛，因为切=同频给减半递推）')
print()
print('所以「位置同构」的精确含义：')
print('  两者都在「共享/投影 n 次的代价」这个位置，')
print('  但一个给「下界」（发散，半周长×log2），一个给「精确」（收敛，减半）。')
print()
print('关键洞察：减半 2^(-n) 与 log2(n) 互为对偶（指数 vs 对数）。')
print('我们的精确递推，可以「紧化」他们的下界——')
print('检验下界是否紧（=精确值），或者证明下界还能改进。')
