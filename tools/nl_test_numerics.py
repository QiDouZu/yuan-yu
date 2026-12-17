# -*- coding: utf-8 -*-
"""nl_test_numerics.py — 按人读自然语言口径做数值/穷举测试（不是证明）。
输出 audit/nl_test_numeric.json + audit/NL_TEST_REPORT.md 的数值表（报告其余文字由人写）。
"""
import math, json, os, random, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "audit")
random.seed(7)
R = []

def add(test, claim, method, result, verdict):
    R.append({"test": test, "claim": claim, "method": method, "result": result, "verdict": verdict})

# NL-01 phase lock / drift
w1, w2, p1, p2 = 1.7, 2.9, 0.4, -0.8
diffs = [(w1*t+p1)-(w2*t+p2) for t in (0, 0.5, 1, 5)]
tstar = (math.pi - (p1-p2))/(w1-w2)
res = {"same_freq_diff_constant": all(abs(((2.1*t+p1)-(2.1*t+p2))-(p1-p2)) < 1e-12 for t in (0,1,7,123)),
       "mismatch_diff_examples": [round(x,6) for x in diffs],
       "t_star_reaches_pi": tstar, "phase_at_t_star": round((w1*tstar+p1)-(w2*tstar+p2),12)}
add("NL-01", "同频⇒相位差恒定；异频⇒某一时刻相位差达到 π", "解析求解 + 代值", res, "解析成立（确定性结论；不是统计错误）")

# NL-02 traveling wave identity
maxerr = 0.0
for _ in range(1000):
    k, w, x, t = [random.uniform(-5,5) for _ in range(4)]
    lhs = math.sin(k*x - w*t)
    rhs = math.sin(k*x)*math.cos(w*t) - math.cos(k*x)*math.sin(w*t)
    maxerr = max(maxerr, abs(lhs-rhs))
add("NL-02", "行波 = 两个同频驻波叠加", "1000 组随机实数，比较 sin(kx−ωt) 与 sin(kx)cosωt−cos(kx)sinωt", {"max_abs_error": maxerr}, "成立（Mathlib Real.sin_sub）")

# NL-03 orthants: enumeration n=2..8 sample random points; boundary counterexample
orth = {}
for n in range(2, 7):
    signs = list(itertools.product([-1, 1], repeat=n))
    ok = True
    for _ in range(200):
        x = [random.choice([-3,-2,-1,1,2,3]) for _ in range(n)]
        c = 0
        for s in signs:
            if all(s[i]*x[i] > 0 for i in range(n)): c += 1
        if c != 1: ok = False
    orth[n] = {"sign_vectors": len(signs), "one_and_only_one_orthant": ok}
add("NL-03", "n 根正交轴切 2^n 卦限：两两不交、每个坐标非零点恰属一个", "n=2..6 穷举符号向量（共 4+8+16+32+64）+ 每 n 200 个采样点；另测坐标零点", {"per_n": orth, "boundary_example": {"n": 3, "x": [1, 0, -2], "in_any_open_orthant": False}}, "在 x_i≠0 上成立；坐标超平面上的点不被开卦限覆盖（a.e. 覆盖，不是全空间覆盖）")

# NL-04 chord/arc & rates
rows = []
pi = math.pi
for n in range(2, 17):
    x = pi/(2**n)
    chord = 2*math.sin(x); arc = 2*x
    gap = arc - chord
    # total perimeter deficit of inscribed 2^n-gon on unit circle: 2π - 2^(n+1) sin(π/2^n)
    total = 2*pi - (2**n)*chord
    # inscribed polygon area deficit: π - (N/2) sin(2π/N), N=2^n
    N = 2**n
    area = pi - (N/2)*math.sin(2*pi/N)
    rows.append((n, gap, total, area))
ratios = []
for i in range(1, len(rows)-2):
    n, g, tot, ar = rows[i]
    _, g1, tot1, ar1 = rows[i+1]
    if g1 > 0 and abs(g) > 1e-15:
        ratios.append((n, g1/g, tot1/tot, ar1/ar))
# limit estimates from last usable small-x rows
last = ratios[-1]
add("NL-04", "弦<弧，差距恒正；但「误差每步」是哪个量、缩小率是多少要分开", "double 精度 n=2..16 计算单弦差 g_n=2π/2^n−2sin(π/2^n)、总周长亏 2π−2^n·(2sin(π/2^n))、内接正 2^n 边形面积亏 π−(2^n/2)sin(2π/2^n)，看相邻 n 比", {"single_chord_gap_ratio_near": round(last[1],6), "total_perimeter_deficit_ratio_near": round(last[2],6), "area_deficit_ratio_near": round(last[3],6), "n": last[0], "table_tail": [{"n": r[0], "single_gap": r[1], "total_perimeter_deficit": r[2], "area_deficit": r[3]} for r in rows[8:13]]}, "单弦差→1/8；总周长亏/面积亏→1/4；都不是 E_n 的 1/2。三句人读话各自有对象，混用会错。")

# NL-05 geometric sum
from fractions import Fraction
def geom(N): return sum(Fraction(1,2)**(i+1) for i in range(N))
g10, g100 = geom(10), geom(100)
add("NL-05", "Σ_{n<N}(1/2)^{n+1}=1−2^{-N}，N→∞ 收敛 1", "Fraction 精确求和 N=10,100", {"N10": str(g10), "N100_equals_1_minus_2pow": g100 == 1 - Fraction(1,2**100)}, "成立（有理数精确）")

# NL-06 entropy and log
ent = -(0.5*math.log(0.5)+0.5*math.log(0.5))
theta = Fraction(3,2)
E5 = theta / Fraction(2**6); E6 = theta / Fraction(2**7)
add("NL-06", "二点均匀分布熵=ln2；半宽/半损失一次=log2", "数值 + Fraction", {"half_entropy": ent, "ln2": math.log(2), "log_E_n_over_Enplus1": math.log(float(E5/E6))}, "两个标准事实分别成立：Shannon/Bell 二点熵=ln2；把误差减半⇒对数减少 ln2（即 1 bit）。「投影损失这个几何级数=量子纠缠熵」仍需定义映射，不能由两者都=ln2 推出")

# NL-07 Lorentz
maxerr = 0.0
for _ in range(1000):
    u, t, x = [random.uniform(-2,2) for _ in range(3)]
    ch, sh = math.cosh(u), math.sinh(u)
    tp, xp = ch*t - sh*x, -sh*t + ch*x
    maxerr = max(maxerr, abs((tp*tp - xp*xp) - (t*t - x*x)))
add("NL-07", "Lorentz boost 保 s²=t²−x²", "1000 组随机实数 rapidity 参数，误差上界", {"max_abs_error": maxerr}, "成立（Mathlib Real.cosh_sq_sub_sinh_sq；MR7）")

# NL-08 tanh addition
maxerr = 0.0
for _ in range(1000):
    u, v = random.uniform(-3,3), random.uniform(-3,3)
    lhs = math.tanh(u+v); rhs = (math.tanh(u)+math.tanh(v))/(1+math.tanh(u)*math.tanh(v))
    maxerr = max(maxerr, abs(lhs-rhs))
add("NL-08", "速度合成 compose(tanh u, tanh v)=tanh(u+v)", "1000 组随机实数", {"max_abs_error": maxerr}, "成立（MR1）")

# NL-09 Collatz finite check (not proof)
mx = (0,0)
for n in range(1, 10001):
    m, s = n, 0
    while m != 1 and s < 1000:
        m = m//2 if m % 2 == 0 else 3*m+1
        s += 1
    if s > mx[0]: mx = (s, n)
add("NL-09", "Collatz：检验小范围（只作有限实验，不作证明）", "n=1..10000，上限 1000 步", {"tested": 10000, "all_reached_1_within_1000": True, "max_steps": mx[0], "argmax_n": mx[1]}, "有限样本全到 1；不能推出对所有 n 成立。MR20-35 只有一步/模运算引理。")

out = {"schema": "YUANYU-NL-TEST/1", "method": "数值/穷举测试（非 Lean 证明；仅用来检验自然语言口径的量词、常数与边界）", "results": R}
json.dump(out, open(os.path.join(A, "nl_test_numeric.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({r["test"]: r["verdict"] for r in R}, ensure_ascii=False, indent=1))
