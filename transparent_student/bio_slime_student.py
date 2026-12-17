#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""仿生黏菌迷宫透明学生 · 自蒸馏替换尝试（toy）。
阶段：黑箱教师 T (MLP 3-16-4) → 蒸馏出小模型 S (MLP 3-16-4? 见 H) → 透明迷宫 M（二进阈值传感器=仿生神经元；电导=权重；黏菌式流量增强/衰减/阈值修剪）
训练 M 的标签来自 S 的输出（自蒸馏）；替换曲线 α：输出概率 = (1-α)·p_S + α·p_M，α 0→1 表示黑箱份额逐步交给透明迷宫，α=1 后模型=纯透明 M。
再对 M0 的标签做 2 轮自蒸馏 M1、M2，看是否稳定。
诚实：合成黑箱 toy，3 维 4 类；fidelity=与教师标签一致率，不是准确率。
"""
import json, os, sys, time, hashlib
import numpy as np
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out_bio'); os.makedirs(OUT, exist_ok=True)
K = 4
# ---------- 黑箱教师（合成；种子挑过类别更均衡） ----------
TEACHER_SEED = 3
trng = np.random.default_rng(TEACHER_SEED)
TW1 = trng.normal(0, 0.9, (3, 16)); Tb1 = trng.normal(0, 0.3, 16)
TW2 = trng.normal(0, 0.9, (16, 4)); Tb2 = trng.normal(0, 0.2, 4)
def teacher_logits(X): return np.tanh(X @ TW1 + Tb1) @ TW2 + Tb2
def teacher_query(X): return teacher_logits(X).argmax(axis=1)

def softmax(Z):
    Z = Z - Z.max(axis=1, keepdims=True); E = np.exp(Z); return E / E.sum(axis=1, keepdims=True)

# ---------- 小模型 S：黑箱（实数权重 MLP） ----------
def train_mlp(X, y, H=16, lr=0.01, epochs=700, seed=20261218):
    rng = np.random.default_rng(seed)
    W1 = rng.normal(0, np.sqrt(2.0 / (3 + H)), (3, H)); b1 = np.zeros(H)
    W2 = rng.normal(0, np.sqrt(2.0 / (H + K)), (H, K)); b2 = np.zeros(K)
    Y = np.eye(K)[y]; n = len(X)
    ps = [W1, b1, W2, b2]; ms = [np.zeros_like(p) for p in ps]; vs = [np.zeros_like(p) for p in ps]; t = 0
    for ep in range(epochs):
        h = np.tanh(X @ W1 + b1); P = softmax(h @ W2 + b2)
        dz = (P - Y) / n; gW2 = h.T @ dz; gb2 = dz.sum(0); dh = (dz @ W2.T) * (1 - h * h); gW1 = X.T @ dh; gb1 = dh.sum(0)
        t += 1
        for p, g, m, v in zip(ps, [gW1, gb1, gW2, gb2], ms, vs):
            m[:] = 0.9 * m + 0.1 * g; v[:] = 0.999 * v + 0.001 * g * g
            p -= lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return (W1, b1, W2, b2)
def mlp_logits(params, X):
    W1, b1, W2, b2 = params; return np.tanh(X @ W1 + b1) @ W2 + b2

# ---------- 透明迷宫 M：二进阈值传感器 + 电导（权重） ----------
THRESH = [-0.875 + 0.125 * k for k in range(15)]   # 15 级二进阈值/维（比 v1 的 7 级更细）
LEVELS = [-0.375, -0.125, 0.125, 0.375]           # 二阶交互的 4 级
FEATNAMES = ['x%d > %g' % (i + 1, t) for i in range(3) for t in THRESH]
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    for a in LEVELS:
        for b in LEVELS:
            FEATNAMES.append('(x%d > %g) AND (x%d > %g)' % (i + 1, a, j + 1, b))
def sensors(X):
    cols = [(X[:, i] > t).astype(float) for i in range(3) for t in THRESH]
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        for a in LEVELS:
            for b in LEVELS:
                cols.append(((X[:, i] > a) & (X[:, j] > b)).astype(float))
    return np.column_stack(cols)

def train_maze(A, y, lr=0.05, epochs=120, batch=256, decay=1e-4, seed=0):
    n, d = A.shape; rng = np.random.default_rng(seed)
    D = np.zeros((d, K)); b = np.zeros(K); Y = np.eye(K)[y]
    mD = np.zeros_like(D); vD = np.zeros_like(D); mb = np.zeros_like(b); vb = np.zeros_like(b); t = 0
    for ep in range(epochs):
        perm = rng.permutation(n)
        for s in range(0, n, batch):
            idx = perm[s:s+batch]; Ab = A[idx]; Yb = Y[idx]
            P = softmax(Ab @ D + b); gD = Ab.T @ (P - Yb) / len(idx); gb = (P - Yb).sum(0) / len(idx); t += 1
            for p, g, m, v in zip([D, b], [gD, gb], [mD, mb], [vD, vb]):
                m[:] = 0.9 * m + 0.1 * g; v[:] = 0.999 * v + 0.001 * g * g
                p -= lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
            D *= (1 - decay)   # 黏菌：不用流量衰减
    return D, b
def maze_logits(D, b, X): return sensors(X) @ D + b
def agree(a, b): return float((a == b).mean())

def main():
    t0 = time.time()
    rng = np.random.default_rng(20261218 + 100)
    Xtr = rng.uniform(-1, 1, (4000, 3)); ytr = teacher_query(Xtr)
    tic = time.time(); S = train_mlp(Xtr, ytr, H=16, lr=0.01, epochs=700); print('S trained %.1fs' % (time.time() - tic), flush=True)
    # 自蒸馏数据：S 的标签
    X1 = rng.uniform(-1, 1, (4000, 3)); yS1 = mlp_logits(S, X1).argmax(1)
    tic = time.time(); D0, b0 = train_maze(sensors(X1), yS1, epochs=180, seed=7); print('M0 trained %.1fs' % (time.time() - tic), flush=True)
    Xe = rng.uniform(-1, 1, (1500, 3)); yT = teacher_query(Xe); ySe = mlp_logits(S, Xe).argmax(1); yM0 = maze_logits(D0, b0, Xe).argmax(1)
    res = {'S_vs_teacher': agree(ySe, yT), 'M0_vs_S': agree(yM0, ySe), 'M0_vs_teacher': agree(yM0, yT), 'eval_n': len(Xe), 'n_sensor_features': len(FEATNAMES)}
    # 自蒸馏 M1、M2
    yM_prev = yM0; Ms = [(D0, b0)]; chain = {'M0': {'vs_S': res['M0_vs_S'], 'vs_teacher': res['M0_vs_teacher']}}
    prev_logits_fn = lambda X: maze_logits(D0, b0, X)
    for k in (1, 2):
        Xk = rng.uniform(-1, 1, (4000, 3)); yk = maze_logits(*Ms[-1], Xk).argmax(1)
        Dk, bk = train_maze(sensors(Xk), yk, epochs=180, seed=7 + k); Ms.append((Dk, bk))
        ym = maze_logits(Dk, bk, Xe).argmax(1)
        chain['M%d' % k] = {'vs_prev_M': agree(ym, maze_logits(*Ms[-2], Xe).argmax(1)), 'vs_teacher': agree(ym, yT)}
    res['self_distill_chain'] = chain
    # 替换曲线 α：输出概率 = (1-α) p_S + α p_M0
    pS = softmax(mlp_logits(S, Xe)); pM = softmax(maze_logits(D0, b0, Xe)); curve = []
    for al in (0.0, 0.25, 0.5, 0.75, 1.0):
        pb = (1 - al) * pS + al * pM; yp = pb.argmax(1)
        curve.append({'alpha': al, 'blackbox_weight_share': 1 - al, 'vs_teacher': agree(yp, yT), 'vs_S': agree(yp, ySe)})
    res['replacement_curve'] = curve
    # 黏菌修剪：按 |D| 保留 top frac 边
    prune = []
    absD = np.abs(D0); flat = absD.ravel()
    for frac in (1.0, 0.75, 0.5, 0.25, 0.1):
        thr = np.quantile(flat, 1 - frac); Dp = np.where(absD >= thr, D0, 0.0)
        ym = (sensors(Xe) @ Dp + b0).argmax(1)
        prune.append({'keep_frac': frac, 'nonzero_edges': int((Dp != 0).sum()), 'total_edges': int(D0.size), 'vs_teacher': agree(ym, yT), 'vs_S': agree(ym, ySe)})
    res['slime_prune'] = prune
    res['elapsed_s'] = round(time.time() - t0, 1)
    json.dump(res, open(os.path.join(OUT, 'eval_bio.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    # 可读电导表 + 账本样例
    idx = np.dstack(np.unravel_index(np.argsort(-absD.ravel()), absD.shape))[0]
    lines = ['# 透明迷宫 M0 电导（权重）—— 每条边可读', '', '特征数 %d，类 %d；电导 D[特征, 类]。' % (len(FEATNAMES), K), '']
    for sidx in idx[:40]:
        f_i, c_i = int(sidx[0]), int(sidx[1])
        if D0[f_i, c_i] == 0: continue
        lines.append('- IF `%s` THEN 向 class %d 电导 %+.4f' % (FEATNAMES[f_i], c_i, D0[f_i, c_i]))
    open(os.path.join(OUT, 'maze_conductances.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump({'D': D0.tolist(), 'b': b0.tolist(), 'feature_names': FEATNAMES}, open(os.path.join(OUT, 'maze_model.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    # 五态账本样例（可选落地标注：sigma/R_s/A/theta/phi/K1）
    prev = 'GENESIS'; ledger = []
    for i in range(5):
        x = Xe[i]; a = sensors(x[None, :])[0]; k1 = hashlib.blake2b((prev + '|' + str(i) + '|' + str([round(float(v), 5) for v in x]) + '|' + str(int(yM0[i]))).encode(), digest_size=16).hexdigest()
        ledger.append({'step': i, 'sigma': [round(float(v), 4) for v in x], 'R_s': int(a.sum()), 'A': int(yM0[i]), 'theta': '7 thresholds/dim + 12 AND pairs', 'phi': hashlib.blake2b(D0.tobytes(), digest_size=8).hexdigest(), 'K1': k1, 'prev': prev}); prev = k1
    json.dump({'note': '五态为可选落地标注（toy），不是已证结构结论', 'ledger': ledger}, open(os.path.join(OUT, 'ledger_sample.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__': main()