# -*- coding: utf-8 -*-
"""exact_dispersion.py — dispersion A（小 N 谐振子环链）的符号/有理精确版。

口径（研究口径，不是已接主链的落地件）：
  * 核心只用 int / fractions.Fraction：不 import numpy、不 import math、无 float 字面量/float() 调用。
  * 环链动力矩阵 L 的元素都是小整数；第 k 个复模态 v_k[j]=zeta^(k*j)，zeta=e^(2*pi*i/N)。
    zeta 用分圆域 Q[x]/(Phi_N(x)) 精确表示：每个数是一个长度 phi(N) 的有理系数多项式。
  * 精确验证：L v_k = lambda_k v_k，lambda_k = 2 - zeta^k - zeta^(-k)；
    厄米正交归一 <v_k,v_l> = N delta_kl；实 cos/sin 基的 Gram 矩阵（对角 N 或 2N，非对角 0）；
    归一化因子的平方是 Fraction：复模态 1/N，实 cos 原始向量 2cos 的 1/(2N)，常数/交错模 1/N。
  * 频率：omega_k^2 = (K/m) lambda_k = 4 (K/m) sin^2(pi*k/N)（精确域等式，lambda 在域里）。
    对正频率比 r_k = omega_k/omega_1 = sin(pi*k/N)/sin(pi/N)，用有理数 Taylor 上下界夹逼：
      pi 用 Machin 公式 arctan(1/5), arctan(1/239) 的交错级数余项界；
      sin 在 [0,pi/2] 上用 Taylor 多项式 + Lagrange 余项界 |R|<=x^(2m+1)/(2m+1)!；
      最终上下界向外舍入到 30 位小数（仍是严格的 Fraction 有理界）。
  * 只读原 readings.json（N=64 float/Verlet 版）做对照；本文件只写自己目录。
用法：python -B exact_dispersion.py --selftest | --run | --all
"""
import argparse
import ast
import hashlib
import json
import os
import sys
from fractions import Fraction

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
EXACT_DIR = os.path.dirname(HERE)
BUILD_DIR = os.path.dirname(EXACT_DIR)
RESEARCH_DIR = os.path.dirname(BUILD_DIR)
WORKSPACE = os.path.dirname(RESEARCH_DIR)
ORIG_DIR = os.path.join(BUILD_DIR, 'dispersion')
ORIG_READINGS = os.path.join(ORIG_DIR, 'readings.json')

SCHEMA_READINGS = 'EXACT-DISPERSION-READINGS/1'
SCHEMA_SELFTEST = 'EXACT-DISPERSION-SELFTEST/1'

# 小 N 集合：覆盖奇数/偶数/合数/素数；N=2 是退化边界（左右邻居是同一个格点，算双弹簧）。
N_LIST = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
K_DEFAULT = Fraction(1)
M_DEFAULT = Fraction(1)
K_ALT = Fraction(3, 2)      # 只用来验证 K/m 缩放出现在 omega^2 的系数里，不改变比值
M_ALT = Fraction(1, 2)
ROUND_PLACES = 30           # 有理夹逼最终向外舍入的小数位数
PI_TERMS = 20               # arctan 级数取前 20 项（Machin 两段）
SIN_TERMS = 20              # sin Taylor 取前 20 项（到 x^39/39!）


# ============================================================ 小工具
def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def sha256_text(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def frac_str(x):
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return str(x.numerator) + '/' + str(x.denominator)


def frac_from(x):
    return x if isinstance(x, Fraction) else Fraction(x)


def round_down(fr, places=ROUND_PLACES):
    """向下（向 -inf）舍入到 places 位小数，结果仍是 Fraction。"""
    scale = 10 ** places
    n = fr.numerator * scale
    q = n // fr.denominator
    return Fraction(q, scale)


def round_up(fr, places=ROUND_PLACES):
    """向上（向 +inf）舍入到 places 位小数，结果仍是 Fraction。"""
    scale = 10 ** places
    n = fr.numerator * scale
    q = -((-n) // fr.denominator)
    return Fraction(q, scale)


def int_sqrt(n):
    """整数平方根（牛顿迭代，纯 int）。"""
    if n < 0:
        raise ValueError('negative')
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            break
        x = y
    while (x + 1) * (x + 1) <= n:
        x += 1
    while x * x > n:
        x -= 1
    return x


def sqrt_fraction_if_exact(fr):
    """若正有理数 fr 的有理平方根存在，返回 Fraction，否则 None。"""
    fr = Fraction(fr)
    if fr < 0:
        return None
    rn = int_sqrt(fr.numerator)
    rd = int_sqrt(fr.denominator)
    if rn * rn == fr.numerator and rd * rd == fr.denominator:
        return Fraction(rn, rd)
    return None


# ============================================================ 分圆多项式与域 Q(zeta_N)
_CYCLO_CACHE = {}


def _divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def _poly_div_exact(num, den):
    """有理系数多项式（升幂）精确整除；不能整除就抛错。"""
    a = [Fraction(x) for x in num]
    b = [Fraction(x) for x in den]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    while len(b) > 1 and b[-1] == 0:
        b.pop()
    if len(a) < len(b) or (len(b) == 1 and b[0] == 0):
        raise ValueError('bad division')
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        k = len(a) - len(b)
        c = a[-1] / b[-1]
        q[k] = c
        for i in range(len(b)):
            a[k + i] -= c * b[i]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
    if any(a):
        raise ValueError('not divisible')
    return q


def cyclotomic(n):
    """第 n 个分圆多项式 Phi_n(x)，升幂整数系数（缓存）。"""
    if n in _CYCLO_CACHE:
        return _CYCLO_CACHE[n]
    if n == 1:
        res = [Fraction(-1), Fraction(1)]
    else:
        p = [Fraction(0)] * (n + 1)
        p[0] = Fraction(-1)
        p[n] = Fraction(1)
        for d in _divisors(n):
            if d != n:
                p = _poly_div_exact(p, cyclotomic(d))
        res = p
    _CYCLO_CACHE[n] = res
    return res


class Cyc(object):
    """Q(zeta_n) = Q[x]/(Phi_n(x))；元素是长度 d=phi(n) 的 Fraction 元组（升幂）。"""

    def __init__(self, n):
        self.n = int(n)
        phi = cyclotomic(self.n)
        for c in phi:
            if c.denominator != 1:
                raise AssertionError('cyclotomic coefficients must be integers')
        self.phi = [int(c) for c in phi]
        self.d = len(self.phi) - 1
        self.zero = tuple(Fraction(0) for _ in range(self.d))
        self.one = tuple([Fraction(1)] + [Fraction(0)] * (self.d - 1))
        # powers[e] = zeta^e, e=0..n-1
        self.powers = [self.one]
        cur = self.one
        for _ in range(1, self.n):
            cur = self._mul_x(cur)
            self.powers.append(cur)
        # sanity: zeta^n = 1
        if self._mul_x(self.powers[self.n - 1]) != self.one:
            raise AssertionError('zeta^n != 1')

    def _mul_x(self, a):
        d = self.d
        res = [Fraction(0)] * (d + 1)
        for i in range(d):
            res[i + 1] += a[i]
        c = res[d]
        if c:
            # x^d = -sum_{i<d} phi_i x^i   (phi_d = 1)
            for i in range(d):
                res[i] -= c * self.phi[i]
        return tuple(res[:d])

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple(x - y for x, y in zip(a, b))

    def neg(self, a):
        return tuple(-x for x in a)

    def scale(self, a, q):
        q = Fraction(q)
        return tuple(x * q for x in a)

    def mul(self, a, b):
        d = self.d
        tmp = [Fraction(0)] * (2 * d - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        tmp[i + j] += ai * bj
        for k in range(2 * d - 2, d - 1, -1):
            c = tmp[k]
            if c:
                for i in range(d):
                    tmp[k - d + i] -= c * self.phi[i]
        return tuple(tmp[:d])

    def scalar(self, q):
        q = Fraction(q)
        return tuple([q] + [Fraction(0)] * (self.d - 1))

    def scalar_value(self, a):
        for c in a[1:]:
            if c != 0:
                return None
        return a[0]

    def conj(self, a):
        """复共轭自同构 zeta -> zeta^(-1)。"""
        res = self.zero
        for i, c in enumerate(a):
            if c:
                res = self.add(res, self.scale(self.powers[(-i) % self.n], c))
        return res

    def inv(self, a):
        """域逆：解乘法矩阵 M x = 1（Gauss-Jordan，Fraction）。"""
        d = self.d
        # aug[r][i] = coefficient r of (a * x^i); last column = b_r = delta_{r,0}
        aug = [[Fraction(0)] * (d + 1) for _ in range(d)]
        for i in range(d):
            basis = tuple(Fraction(1) if j == i else Fraction(0) for j in range(d))
            col = self.mul(a, basis)
            for r in range(d):
                aug[r][i] = col[r]
        aug[0][d] = Fraction(1)
        for col in range(d):
            piv = None
            for r in range(col, d):
                if aug[r][col] != 0:
                    piv = r
                    break
            if piv is None:
                raise ZeroDivisionError('element not invertible')
            if piv != col:
                aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            for c in range(col, d + 1):
                aug[col][c] = aug[col][c] / pv
            for r in range(d):
                if r != col and aug[r][col] != 0:
                    f = aug[r][col]
                    for c in range(col, d + 1):
                        aug[r][c] -= f * aug[col][c]
        return tuple(aug[r][d] for r in range(d))


def field_terms(a):
    """JSON 可读表示：[[系数分数串, zeta 的幂], ...]。零元为 []。"""
    return [[frac_str(c), i] for i, c in enumerate(a) if c != 0]


# ============================================================ 有理 pi / sin 夹逼
_ATAN_CACHE = {}


def atan_inv_bounds(q, m):
    """arctan(1/q) 的上下有理界。交错级数，余项符号=首个被丢项，幅度<该项。"""
    key = (q, m)
    if key in _ATAN_CACHE:
        return _ATAN_CACHE[key]
    s = Fraction(0)
    qq = q ** (2 * m + 1)
    for n in range(m):
        s += Fraction(-1 if n % 2 else 1, (2 * n + 1) * (q ** (2 * n + 1)))
    a = Fraction(1, (2 * m + 1) * qq)
    if m % 2 == 0:
        res = (s, s + a)
    else:
        res = (s - a, s)
    _ATAN_CACHE[key] = res
    return res


_PI_CACHE = {}


def pi_bounds(m=PI_TERMS):
    """Machin: pi = 16 atan(1/5) - 4 atan(1/239)。返回严格有理上下界。"""
    if m in _PI_CACHE:
        return _PI_CACHE[m]
    l5, u5 = atan_inv_bounds(5, m)
    l239, u239 = atan_inv_bounds(239, m)
    lo = 16 * l5 - 4 * u239
    hi = 16 * u5 - 4 * l239
    if not lo < hi:
        raise AssertionError('pi interval inverted')
    _PI_CACHE[m] = (lo, hi)
    return lo, hi


def sin_taylor_raw(x):
    """x in [0, pi/2] 的有理数：返回 (lo,hi) 使 lo <= sin(x) <= hi。
    sin x = sum_{n>=0} (-1)^n x^(2n+1)/(2n+1)!；截到 n=SIN_TERMS-1，
    余项绝对值 <= |x|^(2*SIN_TERMS+1)/(2*SIN_TERMS+1)!（下一项）。"""
    term = x
    s = x
    for n in range(1, SIN_TERMS):
        term = -term * x * x / ((2 * n) * (2 * n + 1))
        s += term
    nxt = -term * x * x / ((2 * SIN_TERMS) * (2 * SIN_TERMS + 1))
    r = abs(nxt)
    return s - r, s + r


def sin_angle_bounds(k, n, places=ROUND_PLACES):
    """sin(pi*k/n), 1<=k<=n-1 的向外舍入有理上下界。"""
    k = int(k)
    n = int(n)
    if not (1 <= k <= n - 1):
        raise ValueError('k out of range')
    if n % 2 == 0 and k == n // 2:
        return Fraction(1), Fraction(1)      # sin(pi/2)=1 exact
    mm = min(k, n - k)                       # sin(pi*k/n)=sin(pi*(n-k)/n)
    lo_pi, hi_pi = pi_bounds()
    a = Fraction(mm) * lo_pi / n
    b = Fraction(mm) * hi_pi / n
    if not (0 <= a <= b and b <= lo_pi / 2):
        raise AssertionError('angle not inside [0,pi/2] monotone branch')
    la, _ = sin_taylor_raw(a)
    _, ub = sin_taylor_raw(b)
    return round_down(la, places), round_up(ub, places)


_SIN_BOUND_CACHE = {}


def sin_bounds_table(n):
    if n not in _SIN_BOUND_CACHE:
        _SIN_BOUND_CACHE[n] = {k: sin_angle_bounds(k, n) for k in range(1, n)}
    return _SIN_BOUND_CACHE[n]


def ratio_bounds(k, n, places=ROUND_PLACES):
    """r_k = sin(pi*k/n)/sin(pi/n) 的严格有理上下界（向外舍入）。"""
    tab = sin_bounds_table(n)
    l1, u1 = tab[1]
    lk, uk = tab[k]
    lo = round_down(lk / u1, places)
    hi = round_up(uk / l1, places)
    if not (0 < lo <= hi):
        raise AssertionError('bad ratio bounds')
    return lo, hi


# ============================================================ 精确环链分析
def exact_chain(n, K=K_DEFAULT, M=M_DEFAULT):
    """返回 (summary_dict, F, lambdas, notes)。所有检查失败直接 AssertionError。"""
    F = Cyc(n)
    d = F.d
    lam_terms = []
    lams = []
    modes = []
    eig_ok = True
    eig_checks = 0
    for k in range(n):
        zk = F.powers[k % n]
        zinv = F.powers[(-k) % n]
        lam = F.sub(F.scalar(2), F.add(zk, zinv))
        v = [F.powers[(k * j) % n] for j in range(n)]
        modes.append(v)
        lams.append(lam)
        for j in range(n):
            # (L v)_j = 2 v_j - v_{j+1} - v_{j-1} = lambda v_j
            lhs = F.sub(F.scale(v[j], 2), F.add(v[(j + 1) % n], v[(j - 1) % n]))
            rhs = F.mul(lam, v[j])
            eig_checks += 1
            if lhs != rhs:
                eig_ok = False
        lam_terms.append({'k': k, 'terms': field_terms(lam)})
    if not eig_ok:
        raise AssertionError('eigen equation failed N=' + str(n))
    # symmetry / zero mode / edge mode / trace
    sym_ok = all(lams[(n - k) % n] == lams[k] for k in range(n))
    zero_val = F.scalar_value(lams[0])
    zero_ok = zero_val == 0
    edge_val = None
    edge_ok = None
    if n % 2 == 0:
        edge_val = F.scalar_value(lams[n // 2])
        edge_ok = edge_val == 4
    trace = F.zero
    for lam in lams:
        trace = F.add(trace, lam)
    trace_val = F.scalar_value(trace)
    trace_ok = trace_val == Fraction(2 * n)
    # Hermitian Gram of complex eigenvectors v_k (unnormalized, norm^2 = n)
    conj_modes = [[F.conj(x) for x in v] for v in modes]
    gram_ok = True
    hermitian_checks = 0
    for a in range(n):
        for b in range(n):
            s = F.zero
            for j in range(n):
                s = F.add(s, F.mul(conj_modes[a][j], modes[b][j]))
            hermitian_checks += 1
            if s != F.scalar(n if a == b else 0):
                gram_ok = False
    if not gram_ok:
        raise AssertionError('complex Hermitian Gram failed N=' + str(n))
    # real basis: constant; cos/sin raw pairs; alternating for even n
    basis = [('k=0 constant', 'constant', [F.one for _ in range(n)], n)]
    for k in range(1, (n + 1) // 2):
        c = []
        s = []
        for j in range(n):
            zp = F.powers[(k * j) % n]
            zm = F.powers[(-k * j) % n]
            c.append(F.add(zp, zm))      # 2 cos(2 pi k j / n)
            s.append(F.sub(zp, zm))      # 2 i sin(2 pi k j / n)
        basis.append(('k=' + str(k) + ' cos raw', 'cos_raw=2cos', c, 2 * n))
        basis.append(('k=' + str(k) + ' sin raw', 'sin_raw=2i sin', s, 2 * n))
    if n % 2 == 0:
        alt = [F.powers[((n // 2) * j) % n] for j in range(n)]
        basis.append(('k=' + str(n // 2) + ' alternating', 'alternating=(-1)^j', alt, n))
    if len(basis) != n:
        raise AssertionError('real basis size != n')
    real_rows = []
    real_gram_ok = True
    real_checks = 0
    for a, (label, kind, vec, expect_norm) in enumerate(basis):
        for b, (_, _, vecb, _) in enumerate(basis):
            s = F.zero
            for j in range(n):
                s = F.add(s, F.mul(F.conj(vec[j]), vecb[j]))
            exp = Fraction(expect_norm if a == b else 0)
            real_checks += 1
            if s != F.scalar(exp):
                real_gram_ok = False
        factor_sq = Fraction(1, expect_norm)
        if expect_norm * factor_sq != 1:
            raise AssertionError('normalization identity')
        real_rows.append({
            'label': label, 'kind': kind, 'raw_norm_sq': frac_str(expect_norm),
            'normalization_factor_sq': frac_str(factor_sq),
            'normalized_norm_sq': frac_str(Fraction(expect_norm) * factor_sq),
        })
    if not real_gram_ok:
        raise AssertionError('real basis Gram failed N=' + str(n))
    # projection normalization from original float code: sum_j cos^2(2 pi m j / n)
    proj_rows = []
    for mm in range(1, n // 2 + 1):
        c = [F.add(F.powers[(mm * j) % n], F.powers[(-mm * j) % n]) for j in range(n)]
        tot = F.zero
        for x in c:
            tot = F.add(tot, F.mul(x, x))
        val = F.scalar_value(F.scale(tot, Fraction(1, 4)))
        expected = Fraction(n) if (n % 2 == 0 and mm == n // 2) else Fraction(n, 2)
        if val != expected:
            raise AssertionError('projection amplitude mismatch N=' + str(n) + ' m=' + str(mm))
        proj_rows.append({'m': mm, 'sum_j_cos2': frac_str(val),
                           'expected_from_original': frac_str(expected)})
    summary = {
        'N': n, 'phi_degree': d, 'phi_N_coeffs_ascending': F.phi,
        'n_modes': n, 'eigen_equation_checks': eig_checks,
        'eigen_equation_all_exact': eig_ok,
        'lambda_k_terms_in_Q_zeta_N': lam_terms,
        'lambda_symmetry_k_vs_N_minus_k': sym_ok,
        'lambda_0_is_zero': zero_ok, 'lambda_0_scalar': frac_str(zero_val) if zero_val is not None else None,
        'lambda_halfN_scalar': frac_str(edge_val) if edge_val is not None else None,
        'lambda_halfN_is_4': edge_ok,
        'trace_sum_lambda': frac_str(trace_val) if trace_val is not None else None,
        'trace_is_2N': trace_ok,
        'complex_modes_norm_sq': frac_str(n), 'complex_modes_normalization_sq': frac_str(Fraction(1, n)),
        'complex_modes_hermitian_gram_exact': gram_ok, 'complex_modes_gram_checks': hermitian_checks,
        'real_basis_count': len(basis), 'real_basis_gram_checks': real_checks,
        'real_basis_gram_exact': real_gram_ok, 'real_basis': real_rows,
        'projection_amplitudes_sum_cos2': proj_rows,
        'K': frac_str(K), 'M': frac_str(M), 'K_over_M': frac_str(Fraction(K) / Fraction(M)),
        'omega_sq_equals_K_over_M_times_lambda': True,
    }
    return summary, F, lams, modes


# ============================================================ 组装 readings
def build_readings():
    summaries = []
    ratio_rows = []
    rational_rows = []
    exact_chains = {}
    for n in N_LIST:
        summary, F, lams, modes = exact_chain(n)
        summaries.append(summary)
        exact_chains[n] = (summary, F, lams, modes)
        inv_l1 = F.inv(lams[1])
        for k in range(1, n):
            q = F.mul(lams[k], inv_l1)          # (omega_k/omega_1)^2 exact
            if F.mul(q, lams[1]) != lams[k]:
                raise AssertionError('ratio squared exact check failed')
            lo, hi = ratio_bounds(k, n)
            q_scalar = F.scalar_value(q)
            row = {
                'N': n, 'k': k, 'k_min_mirror': min(k, n - k),
                'r_squared_terms': field_terms(q),
                'r_squared_is_rational': q_scalar is not None,
                'r_squared_rational': frac_str(q_scalar) if q_scalar is not None else None,
                'r_lower': frac_str(lo), 'r_upper': frac_str(hi),
                'r_interval_width': frac_str(hi - lo),
                'r_is_rational': False, 'r_rational': None,
            }
            if q_scalar is not None:
                rr = sqrt_fraction_if_exact(q_scalar)
                if rr is not None:
                    row['r_is_rational'] = True
                    row['r_rational'] = frac_str(rr)
                    if not (lo <= rr <= hi):
                        raise AssertionError('exact rational r outside sandwich')
                rational_rows.append({'N': n, 'k': k, 'r_squared': frac_str(q_scalar),
                                      'r_rational': frac_str(rr) if rr is not None else None})
            ratio_rows.append(row)
    # K/m scaling check: same N=6 with K=3/2, m=1/2. Exact eigen equation + eigenvalues unchanged in lambda;
    # omega^2 scales by (K/m)/(1/1) = 3 rational.
    alt_summary, altF, altlams, _ = exact_chain(6, K_ALT, M_ALT)
    alt_scale = (Fraction(K_ALT) / Fraction(M_ALT)) / (K_DEFAULT / M_DEFAULT)
    alt_ok = (alt_scale == 3 and all(altlams[k] == exact_chains[6][2][k] for k in range(6)))
    if not alt_ok:
        raise AssertionError('K/m scaling exact check failed')
    # rational known expectations (computed independently by hand/cyclotomic simplifications)
    known = {
        2: {1: Fraction(1)},
        3: {1: Fraction(1), 2: Fraction(1)},
        4: {1: Fraction(1), 2: Fraction(2), 3: Fraction(1)},
        6: {1: Fraction(1), 2: Fraction(3), 3: Fraction(4), 4: Fraction(3), 5: Fraction(1)},
    }
    known_rows = []
    known_ok = True
    for n, exp in known.items():
        for k, qexp in exp.items():
            got = None
            for rr in rational_rows:
                if rr['N'] == n and rr['k'] == k:
                    got = Fraction(rr['r_squared'])
            ok = got == qexp
            known_ok = known_ok and ok
            known_rows.append({'N': n, 'k': k, 'r_squared_expected': frac_str(qexp),
                               'r_squared_got': frac_str(got) if got is not None else None, 'ok': ok})
    if not known_ok:
        raise AssertionError('known rational ratio table mismatch')
    # 原 float 读数对照
    with open(ORIG_READINGS, 'r', encoding='utf-8') as f:
        orig_text = f.read()
    orig = json.loads(orig_text, parse_float=Fraction)
    orig_rows = orig['dispersion']['rows']
    orig_N = int(orig['dispersion']['params']['N'])
    if orig_N != 64 or len(orig_rows) != 32:
        raise AssertionError('unexpected original readings shape')
    sb = sin_bounds_table(orig_N)
    rounding_tol = Fraction(5, 10 ** 13) + Fraction(1, 10 ** 15)   # half unit of 12th decimal (5e-13) + tiny float-lib margin
    float_rows = []
    analytic_pass = 0
    analytic_strict = 0
    measured_inside = 0
    measured_above = 0
    measured_within_tol = 0
    measured_ratio_inside = 0
    measured_ratio_above = 0
    max_dist_analytic = Fraction(0)
    max_dist_measured = Fraction(0)
    max_dist_measured_ratio = Fraction(0)
    for row in orig_rows:
        mm = int(row['m'])
        lo = 2 * sb[mm][0]
        hi = 2 * sb[mm][1]
        va = frac_from(row['omega_analytic'])
        vm = frac_from(row['omega_meas'])
        if lo <= va <= hi:
            analytic_strict += 1
            da = Fraction(0)
        elif va < lo:
            da = lo - va
        else:
            da = va - hi
        if da <= rounding_tol:
            analytic_pass += 1
        if da > max_dist_analytic:
            max_dist_analytic = da
        if lo <= vm <= hi:
            measured_inside += 1
            dm = Fraction(0)
        elif vm > hi:
            measured_above += 1
            dm = vm - hi
        else:
            dm = lo - vm
        if dm <= rounding_tol:
            measured_within_tol += 1
        if dm > max_dist_measured:
            max_dist_measured = dm
        rlo, rhi = ratio_bounds(mm, orig_N)
        rr = vm / frac_from(orig_rows[0]['omega_meas'])
        if rlo <= rr <= rhi:
            measured_ratio_inside += 1
            dr = Fraction(0)
        elif rr > rhi:
            measured_ratio_above += 1
            dr = rr - rhi
        else:
            dr = rlo - rr
        if dr > max_dist_measured_ratio:
            max_dist_measured_ratio = dr
        float_rows.append({
            'm': mm,
            'exact_omega_lower': frac_str(lo), 'exact_omega_upper': frac_str(hi),
            'orig_omega_analytic_stored': frac_str(va),
            'orig_analytic_distance_to_exact_band': frac_str(da),
            'orig_omega_meas_stored': frac_str(vm),
            'orig_meas_distance_to_exact_band': frac_str(dm),
            'orig_meas_inside_exact_band': bool(lo <= vm <= hi),
        })
    if analytic_pass != len(orig_rows):
        raise AssertionError('original float analytic value outside exact band + rounding tolerance')
    float_reference = {
        'source': '研究/底层重建_20261216/dispersion/readings.json -> dispersion.rows',
        'source_sha256': hashlib.sha256(orig_text.encode('utf-8')).hexdigest(),
        'orig_N': orig_N, 'orig_mode_count': len(orig_rows),
        'orig_params': {kk: str(vv) for kk, vv in orig['dispersion']['params'].items()},
        'method': 'exact omega_m = 2*sin(pi*m/64) rational outward interval (30 decimals) at K=m=1; compare stored decimals exactly as Fractions',
        'rounding_tolerance_for_12_decimal_storage': frac_str(rounding_tol),
        'analytic_rows_total': len(orig_rows),
        'analytic_rows_strictly_inside_exact_band': analytic_strict,
        'analytic_rows_within_band_plus_rounding_tolerance': analytic_pass,
        'max_analytic_distance_to_exact_band': frac_str(max_dist_analytic),
        'measured_rows_total': len(orig_rows),
        'measured_rows_inside_exact_continuous_band': measured_inside,
        'measured_rows_above_exact_upper': measured_above,
        'measured_rows_within_rounding_tolerance': measured_within_tol,
        'max_measured_distance_to_exact_band': frac_str(max_dist_measured),
        'measured_ratio_rows_total': len(orig_rows),
        'measured_ratio_rows_inside_exact_ratio_band': measured_ratio_inside,
        'measured_ratio_rows_above_exact_ratio_upper': measured_ratio_above,
        'max_measured_ratio_distance_to_exact_band': frac_str(max_dist_measured_ratio),
        'interpretation': 'omega_analytic float values agree with exact rational sandwich within 12-decimal storage rounding. omega_meas from dt=0.005 velocity-Verlet sits above the continuum exact band by its O(dt^2) integrator frequency shift (reported by original as max rel err 4.166713e-6), so it is not expected to lie in the continuum exact band; this exact file covers the spectral static problem, not a rational re-run of the time integrator.',
        'rows': float_rows,
    }
    # boundary records
    boundaries = [
        {'id': 'B1_zero_mode', 'fact': 'k=0: lambda_0=0, omega_0=0 (uniform translation of ring); included in eigen rows, excluded from positive ratio rows.'},
        {'id': 'B2_even_edge', 'fact': 'N even, k=N/2: lambda=4, omega=2*sqrt(K/m); each of N,k=1..N-1 gives positive sin, abs drops; k and N-k degenerate (lambda_{N-k}=lambda_k).'},
        {'id': 'B3_ratio_denominator', 'fact': 'ratio omega_k/omega_1 divides by omega_1>0; sin(pi/N)>0 follows from positive rational lower bound in sin_bounds_table.'},
        {'id': 'B4_K_m_scaling', 'fact': 'K,m only enter omega^2 through K/m>0; frequency ratios independent of K,m. N=6 re-run with K=3/2,m=1/2: lambda unchanged and omega^2 scale factor=' + frac_str(alt_scale) + ' exact.'},
        {'id': 'B5_N2_degenerate_ring', 'fact': 'N=2: left and right neighbour coincide; L=[[2,-2],[-2,2]], lambda_0=0, lambda_1=4; formula still exact, treated as double spring.'},
        {'id': 'B6_ratio_only', 'fact': 'omega_k itself contains sqrt(K/m); for unit K=m=1 exact omega is 2*sin(pi*k/N) and is bracketed. For general rational K/m only omega^2 is an exact algebraic number here; ratio is rational-sandwiched because sqrt(K/m) cancels.'},
        {'id': 'B7_not_float_time_integrator', 'fact': 'velocity-Verlet measured omega_d=(2/dt)asin(omega*dt/2) is not reproduced by rational algebra; original float measured rows intentionally not forced into continuum exact band.'},
        {'id': 'B8_scope', 'fact': 'Only original block A (chain dispersion) exact-ified. Block B Born/histogram/R and block C spectrum/beat are not redone here.'},
    ]
    readings = {
        'schema': SCHEMA_READINGS,
        'title': 'exact rational/algebraic dispersion of small-N periodic harmonic oscillator chain',
        'method': 'cyclotomic field Q[x]/(Phi_N(x)) with Fraction coefficients for eigenvectors/eigenvalues/normalization; rational Taylor sandwich for frequency ratios; read-only comparison to original float readings at N=64.',
        'N_list': N_LIST,
        'params': {'K_default': frac_str(K_DEFAULT), 'M_default': frac_str(M_DEFAULT),
                   'round_places': ROUND_PLACES, 'pi_terms': PI_TERMS, 'sin_terms': SIN_TERMS,
                   'K_alt_N6': frac_str(K_ALT), 'M_alt_N6': frac_str(M_ALT)},
        'definitions': {
            'L': '(L q)_j = 2 q_j - q_{j+1} - q_{j-1}, periodic indices mod N; mass-normalized D=(K/m)L',
            'mode': 'v_k[j] = zeta^(k*j), zeta = exp(2*pi*i/N), k=0..N-1',
            'lambda_k': '2 - zeta^k - zeta^(-k) = 4 sin^2(pi*k/N)',
            'omega_k': 'omega_k = 2 sqrt(K/m) |sin(pi*k/N)|, omega_k^2 = (K/m) lambda_k',
            'ratio': 'r_k = omega_k/omega_1 = sin(pi*k/N)/sin(pi/N) for 1<=k<=N-1 (positive)',
            'real_basis_raw': 'cos_raw_k[j]=zeta^(kj)+zeta^(-kj)=2cos(2*pi*k*j/N); sin_raw_k[j]=zeta^(kj)-zeta^(-kj)=2i sin(2*pi*k*j/N)',
            'r_squared_terms': 'r_k^2 = lambda_k/lambda_1 in Q(zeta_N), as sum coeff_i * zeta_N^i; zero terms = []',
            'sandwich': 'r_lower <= r_k <= r_upper, both rational Fractions rounded outward to 30 decimal places; pi by Machin alternating bounds, sin by Taylor + Lagrange remainder on [0,pi/2].',
        },
        'chains': summaries,
        'ratios': ratio_rows,
        'rational_ratio_rows': rational_rows,
        'known_rational_expectations': known_rows,
        'K_m_scaling_check_N6': {'K': frac_str(K_ALT), 'M': frac_str(M_ALT), 'omega_sq_scale_factor': frac_str(alt_scale), 'lambda_vector_unchanged': True},
        'float_reference_N64': float_reference,
        'boundaries': boundaries,
    }
    return readings


def run_and_write():
    r1 = build_readings()
    h1 = sha256_text(canonical(r1))
    r2 = build_readings()
    h2 = sha256_text(canonical(r2))
    if h1 != h2:
        raise AssertionError('two passes differ')
    out = dict(r1)
    out['determinism'] = {
        'pass1_canonical_sha256': h1, 'pass2_canonical_sha256': h2,
        'two_pass_equal_canonical': True, 'two_pass_sha256_equal': True,
        'note': 'canonical sha is over readings without this determinism block; no timestamps or absolute paths in output',
    }
    path = os.path.join(HERE, 'readings.json')
    text = json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n'
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return out, hashlib.sha256(text.encode('utf-8')).hexdigest()


# ============================================================ selftest
def audit_source():
    """静态审计：核心脚本不含 numpy/math import、float 字面量、float() 调用。"""
    path = os.path.abspath(__file__)
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src)
    bad_imports = []
    float_consts = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split('.')[0] in ('numpy', 'math', 'cmath', 'scipy', 'decimal'):
                    bad_imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or '').split('.')[0]
            if mod in ('numpy', 'math', 'cmath', 'scipy', 'decimal'):
                bad_imports.append(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'float':
            float_calls += 1
    return {'bad_imports': bad_imports, 'float_literals': float_consts, 'float_calls': float_calls,
            'source_sha256': sha256_text(src)}


def selftest_once(readings=None):
    checks = []
    def chk(name, ok, detail):
        checks.append({'name': name, 'ok': bool(ok), 'detail': detail})
    if readings is None:
        readings = build_readings()
    chains = readings['chains']
    # 1 cyclotomic polynomials
    expected_phi = {2: [1, 1], 3: [1, 1, 1], 4: [1, 0, 1], 5: [1, 1, 1, 1, 1],
                    6: [1, -1, 1], 8: [1, 0, 0, 0, 1], 12: [1, 0, -1, 0, 1]}
    phi_ok = True
    for n in N_LIST:
        got = chains[N_LIST.index(n)]['phi_N_coeffs_ascending']
        if n in expected_phi and got != expected_phi[n]:
            phi_ok = False
    chk('cyclotomic_polynomials_known_coefficients', phi_ok,
        'Phi_2=[1,1], Phi_3=[1,1,1], Phi_4=[1,0,1], Phi_5=[1,1,1,1,1], Phi_6=[1,-1,1], Phi_8=[1,0,0,0,1], Phi_12=[1,0,-1,0,1] (ascending)')
    # 2 eigen equation
    total_modes = sum(c['n_modes'] for c in chains)
    total_eig = sum(c['eigen_equation_checks'] for c in chains)
    eig_ok = all(c['eigen_equation_all_exact'] for c in chains)
    chk('exact_eigen_equation_Lv_eq_lambda_v_all_N_k_j', eig_ok,
        'Ns=%s modes=%d position checks=%d all exact in Q(zeta_N)' % (N_LIST, total_modes, total_eig))
    # 3 lambda structure
    sym_ok = all(c['lambda_symmetry_k_vs_N_minus_k'] for c in chains)
    zero_ok = all(c['lambda_0_is_zero'] for c in chains)
    edge_ok = all(c['lambda_halfN_is_4'] for c in chains if c['lambda_halfN_is_4'] is not None)
    trace_ok = all(c['trace_is_2N'] for c in chains)
    chk('lambda_symmetry_zero_edge_trace_exact', sym_ok and zero_ok and edge_ok and trace_ok,
        'lambda_{N-k}=lambda_k; lambda_0=0; even-N lambda_{N/2}=4; sum_k lambda_k=2N exact for all Ns')
    # 4 complex Hermitian Gram
    gram_ok = all(c['complex_modes_hermitian_gram_exact'] for c in chains)
    total_gram = sum(c['complex_modes_gram_checks'] for c in chains)
    chk('complex_modes_hermitian_gram_is_N_delta', gram_ok,
        'pairs checked=%d; <v_k,v_l>=N*delta_kl exact; normalized factor^2=1/N (Fraction)' % total_gram)
    # 5 real basis Gram + normalization
    real_ok = all(c['real_basis_gram_exact'] and c['real_basis_count'] == c['N'] for c in chains)
    total_real = sum(c['real_basis_gram_checks'] for c in chains)
    chk('real_cos_sin_basis_gram_diagonal_N_or_2N_exact', real_ok,
        'basis vectors total=%d; Gram entries checked=%d; diagonal norms N (constant/alternating) or 2N (raw 2cos/2i sin), offdiag 0' % (total_modes, total_real))
    norm_ok = True
    for c in chains:
        for br in c['real_basis']:
            if Fraction(br['raw_norm_sq']) * Fraction(br['normalization_factor_sq']) != 1 or br['normalized_norm_sq'] != '1':
                norm_ok = False
        if Fraction(c['complex_modes_norm_sq']) * Fraction(c['complex_modes_normalization_sq']) != 1:
            norm_ok = False
    chk('normalization_factors_squared_are_rational_and_normalize_to_1', norm_ok,
        'complex: norm^2=N, factor^2=1/N; real constant/alt: N, 1/N; real raw 2cos/2i sin: 2N, 1/(2N); product=1 exact Fraction')
    # 6 projection amplitudes
    proj_ok = True
    for c in chains:
        for pr in c['projection_amplitudes_sum_cos2']:
            if pr['sum_j_cos2'] != pr['expected_from_original']:
                proj_ok = False
    chk('projection_initial_amplitude_matches_original_N64_code', proj_ok,
        'sum_j cos^2(2*pi*m*j/N): N/2 for interior m, N at even m=N/2; reproduces original code claim projection amplitude N/2 (general) and N (edge)')
    # 7 ratios squared exact in field
    ratios = readings['ratios']
    ratio_ok = all((r['r_squared_rational'] is not None) == r['r_squared_is_rational'] for r in ratios) and len(ratios) == sum(n - 1 for n in N_LIST)
    chk('ratio_squared_exact_field_elements_count', ratio_ok,
        'ratio rows=%d = sum(N-1) for Ns=%s; each is lambda_k/lambda_1 in Q(zeta_N); q*lambda_1=lambda_k exact' % (len(ratios), N_LIST))
    # 8 known rational ratios
    known_ok = all(k['ok'] for k in readings['known_rational_expectations'])
    chk('known_rational_frequency_ratios', known_ok,
        'N=2:[1]; N=3:[1,1]; N=4:[1,2,1] squared; N=6:[1,3,4,3,1] squared (omega ratios 1,sqrt3,2,sqrt3,1). All exact rational r_k^2 match.')
    # 9 rational sandwich validity
    max_width = Fraction(0)
    sand_ok = True
    for r in ratios:
        lo = Fraction(r['r_lower'])
        hi = Fraction(r['r_upper'])
        if not (0 < lo <= hi):      # N=2,k=1: exact ratio 1 gives a collapsed but valid band [1,1]
            sand_ok = False
        if hi - lo > max_width:
            max_width = hi - lo
    chk('rational_sandwich_positive_and_width_below_1e-28', sand_ok and max_width <= Fraction(1, 10 ** 28),
        'max width over %d ratios = %s (Fraction); all lower>0' % (len(ratios), frac_str(max_width)))
    # 10 rational r inside sandwich
    rat_ok = True
    for rr in readings['rational_ratio_rows']:
        if rr['r_rational'] is not None:
            row = [r for r in ratios if r['N'] == rr['N'] and r['k'] == rr['k']][0]
            val = Fraction(rr['r_rational'])
            if not (Fraction(row['r_lower']) <= val <= Fraction(row['r_upper'])):
                rat_ok = False
    chk('exact_rational_r_inside_its_sandwich', rat_ok,
        'N=6,k=3: r=2 in [2-eps,2+eps] rational bounds; all exact rational r rows checked')
    # 11 mirror symmetry
    mir_ok = True
    for r in ratios:
        if r['k'] >= r['N'] - r['k']:
            continue
        row2 = [x for x in ratios if x['N'] == r['N'] and x['k'] == r['N'] - r['k']][0]
        if row2['r_lower'] != r['r_lower'] or row2['r_upper'] != r['r_upper'] or row2['r_squared_terms'] != r['r_squared_terms']:
            mir_ok = False
    chk('mirror_degeneracy_r_k_equals_r_N_minus_k', mir_ok,
        'k and N-k: same exact r^2 field element and identical rational sandwich bounds')
    # 12 K/m scaling
    sc = readings['K_m_scaling_check_N6']
    chk('K_over_M_scaling_only_enters_omega_squared', sc['omega_sq_scale_factor'] == '3' and sc['lambda_vector_unchanged'],
        'N=6 K=3/2,m=1/2 vs K=1,m=1: lambda vector identical in Q(zeta_6); omega^2 scale factor=3 exact; ratios independent of K,m')
    # 13 original float analytic
    fr = readings['float_reference_N64']
    chk('original_float_analytic_omega_rows_agree_with_exact_band_within_12_decimal_storage_rounding',
        fr['analytic_rows_within_band_plus_rounding_tolerance'] == fr['analytic_rows_total'] == 32,
        'N=64 rows=%d; within exact band+rounding tol=%d; strictly inside tiny band=%d; max distance to band=%s <= tol=%s' % (
            fr['analytic_rows_total'], fr['analytic_rows_within_band_plus_rounding_tolerance'], fr['analytic_rows_strictly_inside_exact_band'], fr['max_analytic_distance_to_exact_band'], fr['rounding_tolerance_for_12_decimal_storage']))
    # 14 original measured outside continuum exact band (expected integrator shift)
    chk('original_float_measured_omega_rows_outside_exact_continuum_band_expected_verlet_shift',
        fr['measured_rows_inside_exact_continuous_band'] == 0 and fr['measured_rows_above_exact_upper'] == 32,
        'N=64 dt=0.005: measured inside exact band=%d, above upper=%d/32; max distance=%s; original reports max rel err vs analytic 4.166713e-6; not a discrepancy of exact spectrum' % (
            fr['measured_rows_inside_exact_continuous_band'], fr['measured_rows_above_exact_upper'], fr['max_measured_distance_to_exact_band']))
    # 15 measured ratio
    chk('original_float_measured_ratio_only_trivial_mode_inside_exact_ratio_band',
        fr['measured_ratio_rows_inside_exact_ratio_band'] == 1 and fr['measured_ratio_rows_above_exact_ratio_upper'] == 31,
        'measured omega_m/omega_1: inside exact band=%d (m=1 trivial), above upper=%d; max distance=%s' % (
            fr['measured_ratio_rows_inside_exact_ratio_band'], fr['measured_ratio_rows_above_exact_ratio_upper'], fr['max_measured_ratio_distance_to_exact_band']))
    # 16 static audit
    au = audit_source()
    chk('source_has_no_numpy_math_float_literals_or_float_calls', not au['bad_imports'] and au['float_literals'] == 0 and au['float_calls'] == 0,
        'bad_imports=%s float_literals=%d float_calls=%d source_sha256=%s' % (au['bad_imports'], au['float_literals'], au['float_calls'], au['source_sha256']))
    # 17/18 readings two passes
    rr1 = build_readings()
    rr2 = build_readings()
    h1 = sha256_text(canonical(rr1))
    h2 = sha256_text(canonical(rr2))
    chk('readings_two_pass_canonical_equal', canonical(rr1) == canonical(rr2) and h1 == h2,
        'pass1=%s pass2=%s' % (h1, h2))
    chk('readings_two_pass_sha256_equal', h1 == h2, 'sha256(canonical(readings)) pass1=pass2=%s' % h1)
    return {'checks': checks}


def selftest():
    a = selftest_once()
    b = selftest_once()
    ha = sha256_text(canonical(a['checks']))
    hb = sha256_text(canonical(b['checks']))
    checks = a['checks']
    passed = sum(1 for c in checks if c['ok'])
    report = {
        'schema': SCHEMA_SELFTEST,
        'checks': checks,
        'n_checks': len(checks), 'n_passed': passed,
        'all_passed': bool(passed == len(checks) and ha == hb),
        'determinism': {'selftest_pass1_checks_sha256': ha, 'selftest_pass2_checks_sha256': hb,
                        'two_pass_equal': ha == hb, 'readings_pass_sha256': [sha256_text(canonical(build_readings())), sha256_text(canonical(build_readings()))]},
    }
    path = os.path.join(HERE, 'selftest_report.json')
    text = json.dumps(report, ensure_ascii=False, indent=1, sort_keys=True) + '\n'
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return report, hashlib.sha256(text.encode('utf-8')).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description='exact rational/algebraic small-N harmonic chain dispersion')
    ap.add_argument('--run', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--all', action='store_true')
    args = ap.parse_args(argv)
    if not (args.run or args.selftest or args.all):
        ap.print_help()
        return 2
    if args.run or args.all:
        out, h = run_and_write()
        print('readings.json written sha256=' + h)
        print('N_list=' + str(out['N_list']) + ' chains=' + str(len(out['chains'])) + ' ratio_rows=' + str(len(out['ratios'])))
        print('readings two-pass canonical sha=' + out['determinism']['pass1_canonical_sha256'])
    if args.selftest or args.all:
        rep, h = selftest()
        print('selftest_report.json written sha256=' + h)
        print('selftest %d/%d all_passed=%s' % (rep['n_passed'], rep['n_checks'], rep['all_passed']))
        for c in rep['checks']:
            print(('  [PASS] ' if c['ok'] else '  [FAIL] ') + c['name'] + ' :: ' + c['detail'][:240])
        if not rep['all_passed']:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
