/-
┌─ 来源（阿余口径）──────────────
│ 阿余口径：完整理论清单第 57 条「海森堡不确定」= Cauchy-Schwarz-Lagrange 恒等式
├─ 人话（证什么）────────────────
│ 证 Lagrange 恒等式（Euler 四平方的 n 维推广）+ Cauchy-Schwarz 不等式。
├─ 参考文献────────────────────
│ Mathlib：Finset.sum_mul_sum / Finset.mul_sum（求和分配）
├─ 状态────────────────────────
│ 金级·外部结构互推，exit 0
-/
-- LandHeisenberg.lean — Cauchy–Schwarz–Lagrange 恒等式（ℚ 上）。
-- 两分量：(a1²+a2²)(b1²+b2²) − (a1 b1+a2 b2)² = (a1 b2 − a2 b1)²。
-- 一般 n 分量：(Σ a_i²)(Σ b_i²) − (Σ a_i b_i)² = ½ Σ_i Σ_j (a_i b_j − a_j b_i)²。
-- 推论：ℚ 上 Cauchy–Schwarz 不等式。
import Mathlib

namespace LandHeisenberg

open BigOperators

/-- 两分量 Lagrange 恒等式。 -/
theorem lagrange_two (a1 a2 b1 b2 : ℚ) :
    (a1^2 + a2^2) * (b1^2 + b2^2) - (a1 * b1 + a2 * b2)^2 = (a1 * b2 - a2 * b1)^2 := by
  ring

/-- 一般 n 分量 Lagrange 恒等式的关键展开：ΣΣ 平方 = 2(AB − C²)。 -/
theorem lagrange_sum_sq (n : ℕ) (a b : Fin n → ℚ) :
    ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2
      = 2 * ((∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2) := by
  have hexp : ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2
      = ∑ i : Fin n, ∑ j : Fin n,
          ((a i)^2 * (b j)^2 - 2 * ((a i * b i) * (a j * b j)) + (a j)^2 * (b i)^2) := by
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    ring
  have h1 : ∑ i : Fin n, ∑ j : Fin n, (a i)^2 * (b j)^2
      = (∑ i, (a i)^2) * (∑ j, (b j)^2) := by
    rw [Finset.sum_mul_sum]
  have h3 : ∑ i : Fin n, ∑ j : Fin n, (a j)^2 * (b i)^2
      = (∑ i, (a i)^2) * (∑ j, (b j)^2) := by
    rw [Finset.sum_comm]
    rw [Finset.sum_mul_sum]
  have h2 : ∑ i : Fin n, ∑ j : Fin n, 2 * ((a i * b i) * (a j * b j))
      = 2 * (∑ i, a i * b i) * (∑ j, a j * b j) := by
    have inner : ∀ i : Fin n, ∑ j : Fin n, 2 * ((a i * b i) * (a j * b j))
        = 2 * (a i * b i) * (∑ j, a j * b j) := by
      intro i
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      ring
    rw [Finset.sum_congr rfl (fun i _ => inner i)]
    rw [← Finset.sum_mul, ← Finset.mul_sum]
  rw [hexp]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib]
  rw [h1, h2, h3]
  ring

/-- 一般 n 分量 Lagrange 恒等式（对称形式，无 i<j 条件）。 -/
theorem lagrange_identity (n : ℕ) (a b : Fin n → ℚ) :
    (∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2
      = (1/2 : ℚ) * ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2 := by
  rw [lagrange_sum_sq n a b]
  ring

/-- 推论：ℚ 上的 Cauchy–Schwarz 不等式。 -/
theorem cauchy_schwarz (n : ℕ) (a b : Fin n → ℚ) :
    (∑ i, a i * b i)^2 ≤ (∑ i, (a i)^2) * (∑ i, (b i)^2) := by
  have h := lagrange_identity n a b
  have hnonneg : 0 ≤ (1/2 : ℚ) * ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2 := by
    apply mul_nonneg (by norm_num)
    exact Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg _))
  linarith

end LandHeisenberg
