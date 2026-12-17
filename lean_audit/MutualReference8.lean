/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：维度切分的面，轴切每个面必须不能重合，组合成类球（高维度的灵感）
├─ 人话（这个文件证什么）────────────────────────
│ 证明：n 根正交轴切成 2ⁿ 个卦限（轴切=乘以2），卦限两两不重合（正交=无损），并集覆盖全空间（不丢）。
├─ 参考文献───────────────────────────────────
│ Mathlib：Fintype.card_fun / Fintype.card_fin / Fintype.card_bool（基数计算）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 11：轴切 = 2ⁿ 个不重合的卦限（高维球 = 正交轴切出的面，组合成类球）
   n 根正交轴把 ℝⁿ 切成 2ⁿ 个卦限，卦限两两不重合（正交性），并集覆盖全空间（无损）。-/

namespace MutualReference8

open scoped BigOperators

def orthant (n : ℕ) (s : Fin n → Bool) : Set (Fin n → ℝ) :=
  {x | ∀ i, (if s i then (1 : ℝ) else -1) * x i > 0}

/-- 轴切 = 乘以 2：n 根轴有 2ⁿ 个符号向量，即 2ⁿ 个卦限。-/
theorem axis_cut_doubles (n : ℕ) :
    Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool]

/-- 无损：卦限两两不重合（s ≠ t ⟹ 其卦限不相交）。-/
theorem orthant_disjoint {n : ℕ} (s t : Fin n → Bool) (h : s ≠ t) :
    Disjoint (orthant n s) (orthant n t) := by
  rw [Set.disjoint_left]
  intro x hxs hxt
  have hdiff : ∃ i, s i ≠ t i := by
    by_contra hnone
    apply h
    funext i
    by_contra hne
    exact hnone ⟨i, hne⟩
  rcases hdiff with ⟨i, hi⟩
  have hx_s : 0 < (if s i then (1 : ℝ) else -1) * x i := hxs i
  have hx_t : 0 < (if t i then (1 : ℝ) else -1) * x i := hxt i
  cases hsi : s i <;> cases hti : t i
  · have : s i = t i := by rw [hsi, hti]
    exact hi this
  · simp [hsi, hti] at hx_s hx_t
    linarith
  · simp [hsi, hti] at hx_s hx_t
    linarith
  · have : s i = t i := by rw [hsi, hti]
    exact hi this

/-- 无损：卦限覆盖全空间（去掉坐标轴超平面）。-/
theorem orthant_covers {n : ℕ} (x : Fin n → ℝ) (hx : ∀ i, x i ≠ 0) :
    ∃ s : Fin n → Bool, x ∈ orthant n s := by
  refine ⟨fun i => decide (0 < x i), ?_⟩
  intro i
  by_cases hpos : 0 < x i
  · simp [hpos]
  · have hneg : x i < 0 := lt_of_le_of_ne (le_of_not_gt hpos) (hx i)
    simp [hpos, hneg]

end MutualReference8
