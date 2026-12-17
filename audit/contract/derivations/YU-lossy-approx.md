# 推导记录 · YU-lossy-approx

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

精度递推/割圆是有损逼近：弦<弧，差距恒正（不等式层面；「一类错误=无穷逼近」解释层见 YU-type1-interpret）

形式语句：2sin(π/2^n) < 2π/2^n ∧ 0 < 差

## 假设 H（模型 / 范围）

- θ→θ/2 自变量减半
- Real.sin_lt

scope.regime: exact

domain: θ→θ/2 二分：2sin(π/2^n) < 2π/2^n 且差恒正（弦<弧，不等式层）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### chord_less_than_arc（lean_audit/MutualReference9.lean:22）
- P 命题：2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * Real.pi / (2 ^ n : ℝ)
- H 假设：binders=(n : ℕ)；hypotheses=[]；typeclasses=[]；model_tags=['nat', 'real']
- R 规则：style=tactic；tactics=['exact', 'norm_num', 'apply', 'positivity', 'ring_nf', 'have']；lemmas_used=[]；mathlib_hits=['Real.', 'Real.pi', 'Real.sin']
- C 结论：2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * Real.pi / (2 ^ n : ℝ)

### chord_arc_gap_positive（lean_audit/MutualReference9.lean:36）
- P 命题：0 < 2 * Real.pi / (2 ^ n : ℝ) - 2 * Real.sin (Real.pi / (2 ^ n : ℝ))
- H 假设：binders=(n : ℕ)；hypotheses=[]；typeclasses=[]；model_tags=['nat', 'real']
- R 规则：style=tactic；tactics=['linarith']；lemmas_used=['chord_less_than_arc']；mathlib_hits=['Real.', 'Real.pi', 'Real.sin']
- C 结论：0 < 2 * Real.pi / (2 ^ n : ℝ) - 2 * Real.sin (Real.pi / (2 ^ n : ℝ))

## 结论 C

2sin(π/2^n) < 2π/2^n ∧ 0 < 差

## 边界

「一类错误=区间」解释层不在内（另见 YU-type1-interpret）

## 证伪条件

找弦≥弧的反例（已证不存在）；但「一类=区间」标签超出陈述

## 正例

n=2：2sin(π/4)=√2 < 2π/4≈1.5708。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
