# -*- coding: utf-8 -*-
"""exact_adapt_gram — 适应尺语法层的无浮点版：bigram 流畅度 logP 用有理夹逼(atanh级数)，替代 math.log。

ln(x) 夹逼：ln(x)=2*atanh(z), z=(x-1)/(x+1)=(p-q)/(p+q), z<0。
atanh 对 z<0 是单调负项级数；余项界 |tail| <= |z|^(2m+1)/((2m+1)(1-z²))（几何级数界）。
logP = 累加 ln 区间；margin = real - shuffled 区间；lo>0 = 严格更流畅(无浮点)。
"""
import json, os, re, random, collections, sys
from decimal import Decimal, localcontext
sys.set_int_max_str_digits(200000)

def dec(fr, digits=20):
    with localcontext() as ctx:
        ctx.prec = digits
        return str(Decimal(fr.numerator) / Decimal(fr.denominator))
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = r'D:\大肥鱼工作区\研究\自安装_20261213\实例\元矩阵_runtime\库\meta_api'
TERMS = 16   # atanh 级数含到 z^(2*16+1)；余项界按几何级数（z^33 已极小，够严格判定 margin）

# ln(2) 严格夹逼：ln2 = 2*atanh(1/3)，z=1/3 收敛快
_z = Fraction(1, 3); _s = Fraction(0); _zp = _z
for _j in range(TERMS):
    _s += _zp / (2*_j + 1); _zp *= _z * _z
_tail = _z**(2*TERMS+1) / ((2*TERMS+1) * (1 - _z*_z))
LN2 = (2 * _s, 2 * (_s + _tail))

def ln_interval(p, q):
    # ln(p/q) 严格区间，p,q 正整数，0<p<=q。
    # 范围缩减：找 k 使 q <= p*2^k < 2q，则 z=(p2-q)/(p2+q) in [0,1/3]，atanh 收敛快。
    p, q = Fraction(p), Fraction(q)
    if p == q: return (Fraction(0), Fraction(0))
    p2, k = p, 0
    while p2 < q:
        p2 *= 2; k += 1
    z = (p2 - q) / (p2 + q)   # z in [0, 1/3]
    s = Fraction(0); zp = z
    for j in range(TERMS):
        s += zp / (2*j + 1); zp *= z * z
    m = TERMS; z2 = z * z
    tail = z**(2*m+1) / ((2*m+1) * (1 - z2))   # 正项单调，余项 <= tail
    ln_p2q_lo, ln_p2q_hi = 2 * s, 2 * (s + tail)
    return (ln_p2q_lo - k * LN2[1], ln_p2q_hi - k * LN2[0])   # ln(p/q)=ln(p2/q)-k*ln2

def load(n): return [json.loads(l) for l in open(os.path.join(BASE, n), encoding='utf-8') if l.strip()]
def toks(s):
    s = str(s or ''); out = []
    for run in re.findall(r'[\u4e00-\u9fff]+', s): out += [run[i:i+2] for i in range(len(run)-1)]
    out += re.findall(r'[A-Za-z0-9_]+', s.lower())
    return [t for t in out if len(t) >= 2]

mem = load('memories.jsonl'); turns = load('turns.jsonl'); cands = load('candidates.jsonl')
uni = collections.Counter(); bi = collections.Counter()
for m in mem:
    t = toks(m.get('text')); uni.update(t); bi.update(zip(t, t[1:]))
for x in turns:
    t = toks((x.get('question') or '') + ' ' + (x.get('answer') or '')); uni.update(t); bi.update(zip(t, t[1:]))
V = len(uni)

def logp_interval(ts):
    if len(ts) < 2: return (Fraction(-99), Fraction(-99))
    lo = hi = Fraction(0)
    for a, b in zip(ts, ts[1:]):
        l, h = ln_interval(bi.get((a, b), 0) + 1, uni.get(a, 0) + V)
        lo += l; hi += h
    n = len(ts) - 1
    return (lo / n, hi / n)

rng = random.Random(20261216)
rows = []
for c in cands:
    p = str((c.get('payload') or {}).get('proposition') or ''); ts = toks(p)
    if len(ts) < 3: continue
    rl, rh = logp_interval(ts)
    sh = ts[:]; rng.shuffle(sh)
    sl, shh = logp_interval(sh)
    # margin 区间：real - shuffled
    mlo, mhi = rl - shh, rh - sl
    rows.append({'k1': c.get('k1'), 'real': (dec(rl), dec(rh)), 'shuffled': (dec(sl), dec(shh)),
                 'margin': (dec(mlo), dec(mhi)), 'strict_better': bool(mlo > 0), 'n': len(ts)})
rows.sort(key=lambda r: -float(Fraction(r['margin'][0])))
n_better = sum(1 for r in rows if r['strict_better'])
out = {'schema': 'ADAPT-GRAM-EXACT/1', 'vocab': V, 'bigrams': len(bi), 'n_candidates': len(rows),
       'n_strict_better': n_better, 'top': rows[:5], 'bottom': rows[-3:], 'rows': rows}
json.dump(out, open(os.path.join(HERE, 'adapt_gram_exact_readings.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('vocab', V, 'bigrams', len(bi), 'n', len(rows), 'strict_better', n_better)
print('top', [(r['margin'], r['strict_better']) for r in rows[:3]])
print('bottom', [(r['margin'], r['strict_better']) for r in rows[-3:]])
