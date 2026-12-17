/-
┌─ 来源（阿余口径）──────────────
│ N 维耦合补全（多变量=多参照物）
├─ 人话（证什么）────────────────
│ 证 N=3 投影到均值丢 N−1 相对差、耦合加 N−1 相对差轴唯一重建。
├─ 参考文献────────────────────
│ 自造 ℚ 定义，Lean ring
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- CouplingLiftN.lean：N 维耦合接入（N=3 特例的 Lean 证明）。
-- N 个参照物投影到均值丢 N−1 相对差，耦合加 N−1 相对差轴唯一重建。

def proj3 (y : ℚ × ℚ × ℚ) : ℚ := (y.1 + y.2.1 + y.2.2) / 3
def rel3 (y : ℚ × ℚ × ℚ) : ℚ × ℚ :=
  (y.2.1 - proj3 y, y.2.2 - proj3 y)
def lift3 (m d1 d2 : ℚ) : ℚ × ℚ × ℚ := (m - d1 - d2, m + d1, m + d2)

-- 定理A：耦合补（(π, N−1 相对差) 唯一重建）
theorem couple_reconstructs_n3 (a b c : ℚ) :
    lift3 (proj3 (a, b, c)) (rel3 (a, b, c)).1 (rel3 (a, b, c)).2 = (a, b, c) := by
  simp [lift3, proj3, rel3]
  ring_nf

-- 定理B：投影丢（π(1,3,5)=π(3,3,3) 但不同）
theorem proj_not_inj_n3 :
    proj3 (1, 3, 5) = proj3 (3, 3, 3) ∧ ((1, 3, 5) : ℚ × ℚ × ℚ) ≠ (3, 3, 3) := by
  constructor
  · norm_num [proj3]
  · norm_num
