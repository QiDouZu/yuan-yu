# -*- coding: utf-8 -*-
"""透明仿生 AI 真实任务：NIST 谱线（真实数据），诚实测数论特征信号"""
import sys, random, re
sys.path.insert(0, "元语/meta-computing")
from number_theory_principles import NumberTheoryUnit

src = open("元语/twin-brain/twin_ab_spectrum_full.py", encoding="utf-8").read()
rows = []
for m in re.finditer(r'("(Balmer|Lyman)",s*(d+),s*"([d.]+)"', src):
    series, n_hi, wl = m.group(1), int(m.group(2)), float(m.group(3))
    rows.append((series, n_hi, wl))

print(f"=== 透明仿生 AI 真实任务：NIST 谱线（{len(rows)} 条）===")
print()
balmer = [r for r in rows if r[0] == "Balmer"]
lyman = [r for r in rows if r[0] == "Lyman"]
print(f"Balmer 系 {len(balmer)} 条，Lyman 系 {len(lyman)} 条（真实 NIST 观测波长）")
print()

unit = NumberTheoryUnit(base=2, lift=3)
def digits(n, base=10):
    ds = []
    while n > 0:
        ds.append(n % base)
        n //= base
    return ds

def feats(n):
    return [unit.invariant(n), sum(digits(n)), n % 4, len(digits(n)), n % 2]

X = [feats(r[1]) for r in rows]
y = [0 if r[0] == "Balmer" else 1 for r in rows]

def acc(w):
    c = sum(1 for f, label in zip(X, y)
            if (sum(wi*xi for wi, xi in zip(w, f)) > 0) == bool(label))
    return c / len(y)

random.seed(42)
pop = [[random.randint(-3,3) for _ in range(5)] for _ in range(60)]
for gen in range(80):
    scored = sorted(pop, key=lambda w: -acc(w))
    top = scored[:8]
    pop = list(top)
    while len(pop) < 60:
        parent = random.choice(top)
        child = [p + random.choice([-1,0,1]) for p in parent]
        pop.append(child)

best = sorted(pop, key=lambda w: -acc(w))[0]
baseline = len(balmer)/len(rows)
print(f"任务1「系列分类」(Balmer vs Lyman)：")
print(f"  数论特征准确率 {acc(best):.1%}，基线（多数类 Balmer）{baseline:.1%}")
print(f"  结论：{'有信号' if acc(best) > baseline else '无信号（数论特征不决定系列）'}")
print()

wl_balmer = [r[2] for r in balmer]
print(f"任务2「波长预测」（真实 Rydberg 规律）：")
print(f"  Balmer 波长 {min(wl_balmer):.1f}~{max(wl_balmer):.1f} nm（n=3 到 n={max(r[1] for r in balmer)}）")
print(f"  规律 λ=K/(1/4−1/n²)，是「1/n² 物理规律」，不是「数论切」规律")
print()

print("=== 诚实结论 ===")
print("数论特征（切/配对/跳步/不变量）覆盖「数论结构」任务，")
print("不覆盖「物理规律」任务（Rydberg、质数）。")
print("透明仿生 AI 的真实任务边界 = 数论结构（进制、mod、奇偶、切），不是物理规律。")
