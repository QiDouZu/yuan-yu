# -*- coding: utf-8 -*-
"""exact_kuramoto.py — KURAMOTO toy 的精确有理区间版（Fraction / 二进有理外向夹逼）。

模型与原 float 核一致（显式 Euler）：
    theta_i <- theta_i + dt * (omega_i + K * Im(Z * e^{-i theta_i})),  Z=(1/N) sum_j e^{i theta_j}
区别只在数域：theta/omega/dt/K 全是有理数；sin/cos 用 Taylor 级数 + 交错级数余项上界；
每一步的舍入都是向外（floor/ceil）取到 2^-Q 格点，所以每个区间都严格包含真值。
不使用 float 做结构计算；float 只出现在：显示、与原 float 核对照的区间。
只写本文件所在目录（HERE）；不写别处。
用法：python -B exact_kuramoto.py --run | --selftest | --all
"""
import argparse, hashlib, json, math, os, sys, time
from fractions import Fraction
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ORIG_DIR = os.path.dirname(os.path.dirname(HERE))  # 研究/底层重建_20261216 — 只读父目录
ORIG_PY = os.path.join(ORIG_DIR, 'kuramoto', 'kuramoto.py')  # 原 float 核（只读）

SCHEMA_READINGS = 'KURAMOTO-EXACT-READINGS/1'
SCHEMA_SELFTEST = 'KURAMOTO-EXACT-SELFTEST/1'

# ---------------------------------------------------------------- 参数（全部有理）
Q = 640                      # 二进格点小数位；S = 2^Q（压过 500 步区间宽度增长，见 README）
S = 1 << Q
N = 8
THETA0 = [Fraction(1, 8), Fraction(3, 4), Fraction(9, 8), Fraction(5, 4),
          Fraction(7, 4), Fraction(15, 8), Fraction(23, 8), Fraction(3, 1)]
OMEGA0 = [Fraction(x, 4) for x in (-7, -5, -3, -1, 1, 3, 5, 7)]   # 对称、有理、std≈1.146
DT = Fraction(1, 32)         # 0.03125 s，二进有理
STEPS = 500                  # T = STEPS*DT = 15.625
TRANSIENT_FRAC = Fraction(1, 2)
TAIL_FROM = int(STEPS * TRANSIENT_FRAC)   # 250；尾窗 step 251..500（250 个采样）
K_GRID = [Fraction(x) for x in (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1,
          Fraction(5, 4), Fraction(3, 2), Fraction(7, 4), 2, Fraction(5, 2), 3, 4, 6, 8, 12)]
FLOAT_TOL = Fraction(1, 10**9)   # 对照判据：|float 读数 − 精确区间中点| <= 1e-9（外部 float 预算，非精确核误差）
SIN_TERMS = 84               # sin Taylor 含到 j=84；余项 |t_85| 远小于 2^-640


# ---------------------------------------------------------------- 二进格点 + 区间原语
def to_fixed(x):
    """有理数 x -> 缩放 S 的整数；要求分母整除 S（二进有理）。"""
    x = Fraction(x)
    if S % x.denominator != 0:
        raise ValueError('not dyadic at Q=%d: %s' % (Q, x))
    return x.numerator * (S // x.denominator)


def ceil_div(n, d):
    return -((-n) // d)


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def ineg(a):
    return (-a[1], -a[0])


def imul(a, b):
    """区间乘，结果向外取到 1/S 格点。"""
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p) // S, ceil_div(max(p), S))


def idiv_int(a, n):
    """区间除以正整数 n（n>0），向外取整。"""
    return (a[0] // n, ceil_div(a[1], n))


def idiv_point(a, q):
    """区间除以二进要点 q（缩放整数，q>0）：(a/S)/(q/S)=a/q，结果仍缩放 S -> 分子乘 S 再除。"""
    return ((a[0] * S) // q, ceil_div(a[1] * S, q))


def isq(a):
    """区间平方（非负结果）。"""
    if a[0] >= 0:
        lo, hi = a[0], a[1]
    elif a[1] <= 0:
        lo, hi = -a[1], -a[0]
    else:
        return (0, ceil_div(max(a[0] * a[0], a[1] * a[1]), S))
    return ((lo * lo) // S, ceil_div(hi * hi, S))


def isqrt_interval(a):
    """[a0/S,a1/S] 非负 -> sqrt 的外向区间（按 isqrt(a*S)/S）。"""
    if a[0] < 0:
        raise ValueError('sqrt of negative interval')
    lo = math.isqrt(a[0] * S)
    hi = math.isqrt(a[1] * S)
    if hi * hi < a[1] * S:
        hi += 1
    return (lo, hi)


def intersects(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


# ---------------------------------------------------------------- pi 的严格有理夹逼（Machin）
def _atan_inv_interval(m, terms):
    """arctan(1/m)，交错级数：S_terms 与 S_terms+下一项 夹住真值。m 正整数。"""
    s = Fraction(0)
    for k in range(terms):
        s += Fraction((-1) ** k, (2 * k + 1) * (m ** (2 * k + 1)))
    nxt = Fraction((-1) ** terms, (2 * terms + 1) * (m ** (2 * terms + 1)))
    a, b = s, s + nxt
    return (min(a, b), max(a, b))


def pi_enclosure(terms=180):
    """pi = 16 atan(1/5) - 4 atan(1/239)，Machin 公式；Fraction 严格夹逼。"""
    a5 = _atan_inv_interval(5, terms)
    a239 = _atan_inv_interval(239, terms)
    lo = 16 * a5[0] - 4 * a239[1]
    hi = 16 * a5[1] - 4 * a239[0]
    return lo, hi


_PI_LO_F, _PI_HI_F = pi_enclosure()
PI_LO = (_PI_LO_F.numerator * S) // _PI_LO_F.denominator
PI_HI = ceil_div(_PI_HI_F.numerator * S, _PI_HI_F.denominator)
PI_MID = (PI_LO + PI_HI) // 2
HALF_PI = (PI_LO // 2, ceil_div(PI_HI, 2))


# ---------------------------------------------------------------- sin / cos 的严格区间
def sin_taylor_point(R):
    """R 为二进要点（缩放整数），|R|/S < ~1.6。返回 sin(R/S) 的严格区间。

    交错级数 sum_j (-1)^j r^(2j+1)/(2j+1)!，在 |r|<sqrt(6) 时项递减；
    含到 j=SIN_TERMS，余项绝对值 <= 下一项 |t_{J+1}|（交错级数余项界）。
    每一项自身用区间递推并向外取整；逐项加减用区间运算。
    """
    if R < 0:
        return ineg(sin_taylor_point(-R))
    R2 = R * R
    # t_j 的绝对值区间（缩放 S）。t_0 = R 精确。
    tlo = thi = R
    slo = shi = R          # j=0，正号
    for j in range(1, SIN_TERMS + 1):
        D = (2 * j) * (2 * j + 1) * S * S
        tlo = (tlo * R2) // D
        thi = ceil_div(thi * R2, D)
        if j & 1:
            slo -= thi     # 负项：下界用最大绝对值，上界用最小
            shi -= tlo
        else:
            slo += tlo
            shi += thi
    # 余项：下一项 t_{J+1} 的绝对值上界，向两侧放宽
    tlo = (tlo * R2) // ((2 * SIN_TERMS + 2) * (2 * SIN_TERMS + 3) * S * S)
    thi = ceil_div(thi * R2, ((2 * SIN_TERMS + 2) * (2 * SIN_TERMS + 3) * S * S))
    return (slo - thi, shi + thi)


def sin_point(x):
    """二进要点 x（缩放整数）-> sin(x/S) 严格区间。x = k*pi + r，sin x = (-1)^k sin r。"""
    k = (x + PI_MID // 2) // PI_MID
    if k > 0:
        rlo = x - k * PI_HI
        rhi = x - k * PI_LO
    elif k < 0:
        rlo = x - k * PI_LO
        rhi = x - k * PI_HI
    else:
        rlo = rhi = x
    base = sin_taylor_point(rlo)
    w = rhi - rlo
    # r 的区间宽度 w：sin 1-Lipschitz -> sin(r_hi) 与 sin(r_lo) 差 <= w
    out = (base[0] - w, base[1] + w)
    if abs(k) & 1:
        out = ineg(out)
    return out


def sin_interval(theta):
    """区间 theta -> sin(theta) 严格区间（Lipschitz：先算下端点，再放宽区间宽度）。"""
    base = sin_point(theta[0])
    w = theta[1] - theta[0]
    return (base[0] - w, base[1] + w)


def cos_interval(theta):
    """cos(theta) = sin(theta + pi/2)，pi/2 用有理夹逼区间。"""
    return sin_interval(iadd(theta, HALF_PI))


# ---------------------------------------------------------------- 平均场一步（区间）
def state_trig(theta):
    return [sin_interval(t) for t in theta], [cos_interval(t) for t in theta]


def order_from_trig(s_list, c_list):
    """Z_C, Z_S, R 的区间；R = sqrt(Z_C^2 + Z_S^2)。"""
    sc = (0, 0); ss = (0, 0)
    for s in s_list:
        ss = iadd(ss, s)
    for c in c_list:
        sc = iadd(sc, c)
    zc = idiv_int(sc, N)
    zs = idiv_int(ss, N)
    r = isqrt_interval(iadd(isq(zc), isq(zs)))
    return zc, zs, r


def drift_single(omega_i, s_i, c_i, zc, zs, K):
    """omega_i + K*(Z_S*c_i - Z_C*s_i)，全部区间。"""
    cross = isub(imul(zs, c_i), imul(zc, s_i))
    return iadd((omega_i, omega_i), imul((K, K), cross))


def simulate_exact(K, theta0=None, omega0=None, dt=DT, steps=STEPS, tail_from=TAIL_FROM):
    """精确区间版 simulate。返回各读数区间（缩放整数对）。

    漂移用 O(N^2) 直和 sin(theta_j - theta_i) 的区间形式：每项宽度只按 |w_j|+|w_i| 加；
    不用 Z_S*c_i - Z_C*s_i 的区间乘积相减（区间依赖会过估，同步态几乎相等的两项各自带宽度
    再相加，每步放大数倍——实测 Q=96 时约 x2.7/步）。直和每步宽度增长上界约 1+2Kdt。
    """
    theta0 = THETA0 if theta0 is None else theta0
    omega0 = OMEGA0 if omega0 is None else omega0
    Kf = to_fixed(K); dtf = to_fixed(dt)
    theta = [(to_fixed(t), to_fixed(t)) for t in theta0]
    omega = [to_fixed(w) for w in omega0]
    n_tail = steps - tail_from
    n = len(theta)
    r_acc = (0, 0); r2_acc = (0, 0)
    theta_tail = theta if tail_from == 0 else None
    r_final = None
    for step in range(1, steps + 1):
        new_theta = []
        for i in range(n):
            acc = (0, 0)
            ti = theta[i]
            for j in range(n):
                if j == i:
                    continue
                acc = iadd(acc, sin_interval(isub(theta[j], ti)))
            d = iadd((omega[i], omega[i]), imul((Kf, Kf), idiv_int(acc, n)))
            new_theta.append(iadd(ti, imul((dtf, dtf), d)))
        theta = new_theta
        if step == tail_from:
            theta_tail = theta
        if step > tail_from:
            s_list, c_list = state_trig(theta)
            _, _, r = order_from_trig(s_list, c_list)
            r_acc = iadd(r_acc, r)
            r2_acc = iadd(r2_acc, isq(r))
            if step == steps:
                r_final = r
    if r_final is None:
        raise ValueError('tail_from must be < steps')
    R_mean = idiv_int(r_acc, n_tail)
    E_R2 = idiv_int(r2_acc, n_tail)
    varR = isub(E_R2, isq(R_mean))
    if varR[0] < 0:
        varR = (0, varR[1])
    R_std = isqrt_interval(varR)
    # 有效频率：freq_i=(theta_i(end)-theta_i(tail_start))/tail_time
    tail_time = n_tail * dtf            # 缩放整数（tail_time=dt*n_tail 精确二进）
    freqs = [idiv_point(isub(theta[i], theta_tail[i]), tail_time) for i in range(n)]
    fsum = (0, 0); f2sum = (0, 0)
    for f in freqs:
        fsum = iadd(fsum, f)
        f2sum = iadd(f2sum, isq(f))
    fmean = idiv_int(fsum, n)
    fvar = isub(idiv_int(f2sum, n), isq(fmean))
    if fvar[0] < 0:
        fvar = (0, fvar[1])
    freq_std = isqrt_interval(fvar)
    return {'R_mean': R_mean, 'R_std': R_std, 'R_final': r_final, 'freq_mean': fmean,
            'freq_std': freq_std, 'n_tail': n_tail}


# ---------------------------------------------------------------- 显示（十进制串 / float 仅显示与对照）
def dec(x_int, digits=26):
    from decimal import Decimal, localcontext
    with localcontext() as ctx:
        ctx.prec = digits
        return str(Decimal(x_int) / Decimal(S))


def interval_json(iv, digits=26):
    return {'lo': dec(iv[0], digits), 'hi': dec(iv[1], digits), 'lo_num': iv[0], 'hi_num': iv[1]}


def mid_float(iv):
    return float(Fraction(iv[0] + iv[1], 2 * S))


def width_float(iv):
    return float(Fraction(iv[1] - iv[0], S))


# ---------------------------------------------------------------- 原 float 核对照（只读 import）
def load_original():
    import importlib.util
    path = ORIG_PY
    spec = importlib.util.spec_from_file_location('kuramoto_float_readonly', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def float_twin(mod, K, dt=DT, steps=STEPS):
    """原 float 核在原封不动的同一有理初值（转 float）上跑同一 Euler 递推。"""
    init = ([float(t) for t in THETA0], [float(w) for w in OMEGA0])
    return mod.simulate(float(K), N=N, dt=float(dt), steps=steps, transient_frac=float(TRANSIENT_FRAC), init=init)


def float_in_interval(f, iv, tol=FLOAT_TOL):
    """|f − 区间中点| <= tol，用 Fraction 精确判定。返回 (bool, diff Fraction)。"""
    ff = Fraction.from_float(float(f))
    mid = Fraction(iv[0] + iv[1], 2 * S)
    d = ff - mid
    return (abs(d) <= tol, d)


# ---------------------------------------------------------------- readings
def build_readings(with_float=True):
    mod = load_original() if with_float else None
    rows = []
    for K in K_GRID:
        ex = simulate_exact(K)
        row = {'K': str(K), 'K_float': float(K)}
        for key in ('R_mean', 'R_std', 'R_final', 'freq_mean', 'freq_std'):
            row[key] = interval_json(ex[key])
        row['n_tail'] = ex['n_tail']
        if with_float:
            fl = float_twin(mod, K)
            cmp = {}
            for key in ('R_mean', 'R_std', 'R_final', 'freq_mean', 'freq_std'):
                ok, d = float_in_interval(fl[key], ex[key])
                strict = Fraction.from_float(float(fl[key])) >= Fraction(ex[key][0], S) and Fraction.from_float(float(fl[key])) <= Fraction(ex[key][1], S)
                # accepted：或落在 1e-9 float 外部预算内，或（宽区间如强同步 R_std）float 读数严格落在精确区间内
                cmp[key] = {'float': repr(float(fl[key])), 'diff_float_minus_exact_mid': float(d),
                            'within_1e-9': bool(ok), 'strictly_inside_exact_interval': bool(strict),
                            'accepted': bool(ok or strict)}
            row['float_twin'] = cmp
        rows.append(row)
    return rows


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def sha256_text(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def strip_timing(rows):
    return [{k: v for k, v in r.items() if k not in ('seconds', 'float_twin')} for r in rows]


def write_json(path, obj):
    data = json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1) + '\n'
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(data)
    return hashlib.sha256(data.encode('utf-8')).hexdigest(), len(data.encode('utf-8'))


def run_and_write():
    t0 = time.time()
    a = build_readings(with_float=True)
    b = build_readings(with_float=False)   # 第二遍纯精确核
    # 第一遍 a 去掉计时/float 对照后，与第二遍 b 的去计时精确行逐字节比
    a_exact = [{k: v for k, v in r.items() if k not in ('seconds', 'float_twin')} for r in a]
    b_exact = strip_timing(b)
    ca_exact = canonical(a_exact); cb_exact = canonical(b_exact)
    det = {
        'two_pass_exact_equal_canonical': bool(ca_exact == cb_exact),
        'exact_canonical_sha256_pass1': sha256_text(ca_exact),
        'exact_canonical_sha256_pass2': sha256_text(cb_exact),
        'two_pass_sha256_equal': bool(sha256_text(ca_exact) == sha256_text(cb_exact)),
    }
    out = {
        'schema': SCHEMA_READINGS,
        'model': 'exact rational interval Kuramoto toy; explicit Euler; pairwise-sin O(N^2) drift (equivalent to mean-field form)',
        'fixed_point': {'Q_bits': Q, 'S': str(S), 'rounding': 'outward floor/ceil every interval op'},
        'params': {'N': N, 'theta0': [str(t) for t in THETA0], 'omega0': [str(w) for w in OMEGA0],
                   'dt': str(DT), 'steps': STEPS, 'tail_from': TAIL_FROM, 'n_tail': STEPS - TAIL_FROM,
                   'T_total': str(DT * STEPS), 'tail_time': str(DT * (STEPS - TAIL_FROM)),
                   'transient_frac': str(TRANSIENT_FRAC), 'K_grid': [str(k) for k in K_GRID]},
        'pi_enclosure': {'lo': dec(PI_LO), 'hi': dec(PI_HI), 'width': float(Fraction(PI_HI - PI_LO, S)),
                         'method': 'Machin 16*atan(1/5)-4*atan(1/239), alternating-series remainder, Fraction'},
        'sin': {'method': 'Taylor sin, alternating series, %d terms + next-term remainder bound' % SIN_TERMS,
                'input': 'dyadic rational angles; k*pi+r reduction; Lipschitz widening for interval input'},
        'float_compare': {'tol': '1e-9', 'note': 'twin = original float kuramoto.py simulate on same rational init cast to float; accepted = |float-mid|<=1e-9 (external float rounding budget, not exact-kernel error) OR float strictly inside the rigorous exact interval (matters when R_std interval is wider than 1e-9)'},
        'rows': a,
        'determinism': det,
    }
    path = os.path.join(HERE, 'readings.json')
    fsha, nbytes = write_json(path, out)
    out['_file_sha256'] = fsha
    out['_file_bytes'] = nbytes
    out['_seconds'] = round(time.time() - t0, 2)
    return out


# ---------------------------------------------------------------- selftest
def selftest(write=True):
    checks = []
    def chk(name, cond, detail=''):
        checks.append({'name': name, 'ok': bool(cond), 'detail': str(detail)})
    t0 = time.time()
    # 1 pi
    from decimal import Decimal, localcontext
    # 严格判定：已知 pi 的 100 位截断 C 是有理数；验证 下界<=C<=上界，且两者与 C 到小数点后 90 位完全相同。
    # （只查 C 落在夹逼里还不够：C 是截断值；再加 90 位前缀相同说明夹逼确实贴住真 pi 的高位。）
    ref_q = Fraction('3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679')
    lo_q = Fraction(PI_LO, S); hi_q = Fraction(PI_HI, S); wid_q = hi_q - lo_q
    p90 = 10 ** 89
    # ref_q 是 pi 的 100 位截断：真 pi 在 [ref_q, ref_q+10^-100] 内。两区间须相交且高位前缀一致。
    ref_hi = ref_q + Fraction(1, 10 ** 100)
    prefix_ok = (lo_q <= ref_hi and ref_q <= hi_q) and (int(lo_q * p90) == int(hi_q * p90))
    import math as _m
    with localcontext() as ctx:
        ctx.prec = 60
        wdec = Decimal(wid_q.numerator) / Decimal(wid_q.denominator)
        chk('pi_machin_brackets_ref_truncation', prefix_ok, 'computed [lo,hi] intersects truncation bracket [ref,ref+1e-100]; floor(lo*10^89)==floor(hi*10^89)=%s; width=%.3e' % (int(lo_q * p90), float(wdec)))
        chk('pi_width_under_1e-180', wid_q < Fraction(1, 10 ** 180), 'width=%.3e' % float(wdec))
    # 2 fixed representation
    okfix = all(S % Fraction(x).denominator == 0 for x in THETA0 + OMEGA0 + K_GRID + [DT, TRANSIENT_FRAC])
    chk('all_params_dyadic_exact', okfix, 'theta0/omega0/K_grid/dt/transient all denominators divide 2^%d' % Q)
    # 3 sin/cos basics
    s0 = sin_point(0); c0 = cos_interval((0, 0))
    chk('sin0_exact_0', s0 == (0, 0), str(s0))
    chk('cos0_interval_contains_1', c0[0] <= S <= c0[1] and c0[1] - c0[0] < 10**6, 'cos0 width ulps=%d' % (c0[1] - c0[0]))
    # sin(1/2) vs math float only sanity (not used as proof)
    sv = sin_point(to_fixed(Fraction(1, 2)))
    dsin = abs(mid_float(sv) - math.sin(0.5))
    chk('sin_half_matches_float_1e-15', dsin < 1e-15 and width_float(sv) < 1e-24, 'mid=%.17f diff=%.2e width=%.2e' % (mid_float(sv), dsin, width_float(sv)))
    cv = cos_interval((to_fixed(Fraction(1, 2)), to_fixed(Fraction(1, 2))))
    chk('cos_half_matches_float_1e-15', abs(mid_float(cv) - math.cos(0.5)) < 1e-15, 'mid=%.17f diff=%.2e' % (mid_float(cv), abs(mid_float(cv) - math.cos(0.5))))
    # Pythagorean identity over a set of rational angles incl. large
    okp = True; worst = 0.0
    for ang in [Fraction(0), Fraction(1, 8), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5), Fraction(-7, 4), Fraction(25, 2), Fraction(40)]:
        th = (to_fixed(ang), to_fixed(ang))
        s = sin_interval(th); c = cos_interval(th)
        one = iadd(isq(s), isq(c))
        if not (one[0] <= S <= one[1]):
            okp = False
        worst = max(worst, width_float(one))
    chk('sin2_plus_cos2_contains_1', okp, '9 angles up to 40 rad; worst interval width=%.3e' % worst)
    # sin bounds within [-1,1]
    okb = all((lambda r: r[0] >= -S and r[1] <= S)(sin_point(to_fixed(a))) for a in [Fraction(-40), Fraction(-3), Fraction(0), Fraction(3, 8), Fraction(7), Fraction(40)])
    chk('sin_bounds_within_minus1_1', okb, 'endpoints up to |x|=40 rad')
    # 4 order parameter R at all equal phases =1
    eq = [(to_fixed(Fraction(1, 4)), to_fixed(Fraction(1, 4)))] * N
    sl, cl = state_trig(eq); zc, zs, rr = order_from_trig(sl, cl)
    chk('R_all_equal_phases_contains_1', rr[0] <= S <= rr[1], 'R interval width=%.3e ulps=%d' % (width_float(rr), rr[1] - rr[0]))
    # 5 mean-field identity vs direct O(N^2) sin(theta_j - theta_i) on one rational state
    th = [(to_fixed(THETA0[i]), to_fixed(THETA0[i])) for i in range(N)]
    sl, cl = state_trig(th); zc, zs, _ = order_from_trig(sl, cl)
    okm = True; maxover = 0
    for i in range(N):
        mf = drift_single(0, sl[i], cl[i], zc, zs, to_fixed(Fraction(5, 2)))
        direct = (0, 0)
        for j in range(N):
            diff = (th[j][0] - th[i][0], th[j][1] - th[i][1])
            direct = iadd(direct, sin_interval(diff))
        direct = idiv_int(direct, N)
        direct = imul((to_fixed(Fraction(5, 2)),) * 2, direct)
        if not intersects(mf, direct):
            okm = False
        maxover = max(maxover, max(0, max(mf[0] - direct[1], direct[0] - mf[1])))
    chk('meanfield_interval_overlaps_direct_ON2', okm, 'all %d components overlap; max gap=%d ulps' % (N, maxover))
    # 6 K=0 closed form
    r0 = simulate_exact(0, steps=200, tail_from=100)
    # analytic at end: theta0_i + omega_i * dt*steps
    ana = []
    for i in range(N):
        tval = THETA0[i] + OMEGA0[i] * DT * 200
        ana.append((to_fixed(tval), to_fixed(tval)))
    sa, ca_ = state_trig(ana); _, _, r_closed = order_from_trig(sa, ca_)
    chk('K0_closed_form_R_final_encloses_analytic', r_closed[0] >= r0['R_final'][0] - 10**6 and r_closed[1] <= r0['R_final'][1] + 10**6 and intersects(r0['R_final'], r_closed),
        'sim R_final=[%.17f,%.17f] analytic=[%.17f,%.17f]' % (mid_float(r0['R_final']) - width_float(r0['R_final'])/2, mid_float(r0['R_final']) + width_float(r0['R_final'])/2, mid_float(r_closed) - width_float(r_closed)/2, mid_float(r_closed) + width_float(r_closed)/2))
    # freqs at K=0 equal omega_i (up to interval)
    # 7 determinism: same call twice equal; other K differs
    p1 = simulate_exact(4, steps=200, tail_from=100)
    p2 = simulate_exact(4, steps=200, tail_from=100)
    chk('simulate_exact_same_args_identical', p1 == p2, 'dict equal')
    p3 = simulate_exact(12, steps=200, tail_from=100)
    chk('simulate_exact_diff_K_differs', p1['R_final'] != p3['R_final'], 'K=4 vs K=12 R_final mid %.6f vs %.6f' % (mid_float(p1['R_final']), mid_float(p3['R_final'])))
    # 8 interval widths stay tiny on production settings at K=12 (one call already computed again)
    ex = simulate_exact(12)
    chk('interval_width_R_mean_sub_1e-9_K12', width_float(ex['R_mean']) < 1e-9, 'width=%.3e（尾窗后期宽度增长后的实测上界）' % width_float(ex['R_mean']))
    # 9 regimes on exact toy
    ex0 = simulate_exact(0)
    chk('K0_R_mean_below_finite_size_scale', mid_float(ex0['R_mean']) < 0.75, 'R_mean mid=%.6f width=%.2e' % (mid_float(ex0['R_mean']), width_float(ex0['R_mean'])))
    chk('K12_R_mean_above_0.95', mid_float(ex['R_mean']) > 0.95, 'R_mean mid=%.6f width=%.2e' % (mid_float(ex['R_mean']), width_float(ex['R_mean'])))
    chk('K12_freq_std_below_0.1', mid_float(ex['freq_std']) < 0.1, 'freq_std mid=%.3e width=%.2e' % (mid_float(ex['freq_std']), width_float(ex['freq_std'])))
    # 10 big-K value <=1
    chk('K12_R_mean_le_1', ex['R_mean'][1] <= S, 'hi_num<=S')
    npass = sum(1 for c in checks if c['ok'])
    rep = {'schema': SCHEMA_SELFTEST, 'n_checks': len(checks), 'n_passed': npass, 'all_passed': bool(npass == len(checks)),
           'checks': checks}
    if write:
        path = os.path.join(HERE, 'selftest_report.json')
        fsha, _ = write_json(path, rep)
        rep['_file_sha256'] = fsha
    return rep


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser(description='exact rational interval Kuramoto toy')
    ap.add_argument('--run', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args(argv)
    if not (a.run or a.selftest or a.all):
        a.selftest = True
    rc = 0
    if a.run or a.all:
        out = run_and_write()
        print('readings.json sha256=%s bytes=%s seconds=%s' % (out['_file_sha256'], out['_file_bytes'], out['_seconds']))
        print('determinism:', out['determinism'])
        print('pi width=%.3e' % float(Fraction(PI_HI - PI_LO, S)))
        for r in out['rows']:
            ft = r.get('float_twin', {}).get('R_mean', {})
            print('K=%5s R_mean=[%s, %s] w=%.2e float=%s diff=%s ok1e-9=%s' % (
                r['K'], r['R_mean']['lo'][:20], r['R_mean']['hi'][:20],
                float(Fraction(r['R_mean']['hi_num'] - r['R_mean']['lo_num'], S)), ft.get('float', '-'), ft.get('diff_float_minus_exact_mid', '-'), ft.get('within_1e-9', '-')))
    if a.selftest or a.all:
        rep = selftest()
        for c in rep['checks']:
            print('  [%s] %s — %s' % ('OK' if c['ok'] else 'FAIL', c['name'], c['detail']))
        print('selftest: %d/%d %s' % (rep['n_passed'], rep['n_checks'], 'all_passed' if rep['all_passed'] else 'FAILED'))
        if not rep['all_passed']:
            rc = 1
    return rc


if __name__ == '__main__':
    sys.exit(main())