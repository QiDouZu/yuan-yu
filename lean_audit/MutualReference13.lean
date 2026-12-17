/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 40 条「KL 散度 D(p‖q)≥0」+ 第 39 条 Shannon 熵
├─ 人话（证什么）────────────────
│ KL 散度（信息差）永远非负，且 =0 当且仅当两个分布一样。信息论的 Gibbs 不等式
├─ 参考文献────────────────────
│ Mathlib：Real.log_le_sub_one_of_pos（log x ≤ x−1，凹性）/ Real.log_div
└─ 状态：exit 0
-/
import Mathlib

/- 互指 16：KL 散度非负（Gibbs 不等式）——信息论核心
   阿余口径：完整理论清单第 40 条「KL 散度 D(p‖q)≥0」、第 39 条 Shannon 熵。
   证：对 p,q>0，p·ln(p/q) ≥ p−q（核心引理），由 log x ≤ x−1 推出。-/

namespace MutualReference13

open Real

/-- 核心引理：p·ln(p/q) ≥ p−q（KL 每项的非负下界）。
    由 Mathlib 的 log x ≤ x−1 推出（log 的凹性）。-/
theorem kl_lemma (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    p * Real.log (p / q) ≥ p - q := by
  have hqp : 0 < q / p := div_pos hq hp
  have hlog : Real.log (q / p) ≤ q / p - 1 := Real.log_le_sub_one_of_pos hqp
  have hmul : p * Real.log (q / p) ≤ q - p := by
    have h := mul_le_mul_of_nonneg_left hlog (le_of_lt hp)
    calc
      p * Real.log (q / p) ≤ p * (q / p - 1) := h
      _ = q - p := by field_simp [hp.ne']
  have hlog_div : Real.log (p / q) = - Real.log (q / p) := by
    rw [Real.log_div hp.ne' hq.ne']
    rw [Real.log_div hq.ne' hp.ne']
    ring
  rw [hlog_div]
  linarith

/-- KL 散度非负（两点分布版）：D(p‖q) = p₁ln(p₁/q₁)+p₂ln(p₂/q₂) ≥ 0，
    当 p、q 都是概率分布（分量和 = 1）。这是 Gibbs 不等式的核心形式。-/
theorem kl_divergence_nonneg_two (p₁ p₂ q₁ q₂ : ℝ)
    (hp₁ : 0 < p₁) (hp₂ : 0 < p₂) (hq₁ : 0 < q₁) (hq₂ : 0 < q₂)
    (hp : p₁ + p₂ = 1) (hq : q₁ + q₂ = 1) :
    0 ≤ p₁ * Real.log (p₁ / q₁) + p₂ * Real.log (p₂ / q₂) := by
  have h1 := kl_lemma p₁ q₁ hp₁ hq₁
  have h2 := kl_lemma p₂ q₂ hp₂ hq₂
  have hsum : p₁ * Real.log (p₁ / q₁) + p₂ * Real.log (p₂ / q₂) ≥ (p₁ - q₁) + (p₂ - q₂) := by
    linarith
  have hzero : (p₁ - q₁) + (p₂ - q₂) = 0 := by
    calc
      (p₁ - q₁) + (p₂ - q₂) = (p₁ + p₂) - (q₁ + q₂) := by ring
      _ = 1 - 1 := by rw [hp, hq]
      _ = 0 := by ring
  linarith

end MutualReference13
