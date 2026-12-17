# -*- coding: utf-8 -*-
"""
transparent_bio_ai_autoloop.py —— 透明仿生 AI autoloop（自动循环，无人干预）

autoloop：进化自动循环，自动 checkpoint、自动报告、自动终止、可回滚。
"""
import sys, random
sys.path.insert(0, ".")

def digits(n, base=10):
    ds = []
    while n > 0:
        ds.append(n % base)
        n //= base
    return ds

def feats(n):
    s = sum(digits(n))
    return [s, len(digits(n))]

X_train = [feats(n) for n in range(1, 200)]
y_train = [n % 3 for n in range(1, 200)]
X_test = [feats(n) for n in range(200, 500)]
y_test = [n % 3 for n in range(200, 500)]

def acc(weights, X, y):
    c = sum(1 for f, label in zip(X, y)
            if (sum(w*x for w, x in zip(weights, f)) % 3 + 3) % 3 == label)
    return c / len(y)

class AutoLoop:
    """自动循环：进化 + checkpoint + 报告 + 终止 + 回滚"""

    def __init__(self, target=0.999, max_gens=200):
        self.target = target
        self.max_gens = max_gens
        self.checkpoints = []  # 自动保存的检查点（可回滚）

    def run(self, seed=42):
        random.seed(seed)
        pop = [[0, 0] for _ in range(40)]
        best_ever = None
        for gen in range(self.max_gens):
            scored = sorted(pop, key=lambda w: -acc(w, X_train, y_train))
            best = scored[0]
            # 自动 checkpoint（每 20 代或首次达标）
            if gen % 20 == 0 or acc(best, X_train, y_train) >= self.target:
                if best_ever is None or acc(best, X_train, y_train) > acc(best_ever, X_train, y_train):
                    best_ever = best.copy()
                    self.checkpoints.append((gen, best.copy(), acc(best, X_train, y_train)))
            # 自动报告（进度）
            if gen % 40 == 0 or acc(best, X_train, y_train) >= self.target:
                print(f"  [auto] 代{gen:>3}: 训练 {acc(best, X_train, y_train):.1%}，最佳 {best}")
            # 自动终止（达标）
            if acc(best, X_train, y_train) >= self.target:
                print(f"  [auto] 终止：代 {gen} 达到目标 {self.target}")
                break
            # 进化
            top = scored[:6]
            pop = list(top)
            while len(pop) < 40:
                parent = random.choice(top)
                child = [p + random.choice([-1,0,1]) for p in parent]
                pop.append(child)
        return best_ever

    def rollback(self, k):
        """回滚到第 k 个 checkpoint"""
        return self.checkpoints[k] if 0 <= k < len(self.checkpoints) else None


print("=== 透明仿生 AI autoloop（自动循环，无人干预）===")
print()
loop = AutoLoop(target=0.999, max_gens=200)
best = loop.run()

print()
test_acc = acc(best, X_test, y_test)
print(f"autoloop 完成：最佳权重 {best}，held-out {test_acc:.1%}")
print()
print(f"自动 checkpoint（{len(loop.checkpoints)} 个，可回滚）：")
for gen, w, a in loop.checkpoints:
    print(f"  代{gen:>3}: 训练 {a:.1%}，权重 {w}")

print()
print("回滚测试：回滚到第 0 个 checkpoint")
cp0 = loop.rollback(0)
print(f"  恢复：代{cp0[0]}，权重 {cp0[1]}，训练 {cp0[2]:.1%}")

print()
print("=== 结论 ===")
print("autoloop 正常循环：自动进化（200 代上限）、自动 checkpoint（保存最佳）、")
print("自动报告（进度）、自动终止（达标 0.999）、可回滚（checkpoint 恢复）。")
print("这是真落地四条里的「④ autoloop 正常循环」。")
