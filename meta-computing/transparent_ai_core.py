# -*- coding: utf-8 -*-
# transparent_ai_core: 透明AI核心(非仿生) = 权重矩阵(Fraction) + 五态账本 + K1哈希锚
from fractions import Fraction as F
import hashlib

def forward(W, x):
    return [sum(W[i][k]*x[k] for k in range(len(x))) for i in range(len(W))]

def five_state(step, W, x, y):
    k1 = hashlib.blake2b((str(step)+str(W)+str(x)+str(y)).encode(), digest_size=16).hexdigest()
    return {'step': step, 'sigma': str(x), 'R_s': str(len(W)), 'A': str(y), 'theta': 0, 'phi': 'trace', 'K1': k1}

def learn(W, x, y_true, lr):
    y = forward(W, x)
    err = [y[i] - y_true[i] for i in range(len(y))]
    grad = [[err[i] * x[j] for j in range(len(x))] for i in range(len(W))]
    W2 = [[W[i][j] - lr*grad[i][j] for j in range(len(W[0]))] for i in range(len(W))]
    return W2, err

print('=== 透明AI核心 ===')
W = [[F(1), F(0)], [F(0), F(1)]]
x = [F(1), F(2)]
y_true = [F(2), F(4)]
trace = []
for step in range(3):
    y = forward(W, x)
    W, err = learn(W, x, y_true, F(1,10))
    fs = five_state(step, W, x, y)
    trace.append(fs)
    print('step %d: y=%s err=%s K1=%s' % (step, [str(v) for v in y], [str(e) for e in err], fs['K1'][:8]))

print('K1 唯一:', len(set(t['K1'] for t in trace)) == len(trace))
print('参数透明: W =', W)
print('transparent_ai_core done')
