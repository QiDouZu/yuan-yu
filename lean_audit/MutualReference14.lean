/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 41 条「互信息 I(X;Y)≥0」
├─ 人话（证什么）────────────────
│ 互信息=联合分布与独立分布的 KL 散度，永远非负：知道一个变量不会让你对另一个更无知
├─ 参考文献────────────────────
│ Mathlib：Real.log_le_sub_one_of_pos（KL 非负，接 MutualReference13）
└─ 状态：exit 0
-/
import Mathlib

/- 互指 17：互信息非负 I(X;Y) ≥ 0（台账第 41 条）
   互信息 = 联合分布与独立分布乘积的 KL 散度：I = D(P(X,Y) ‖ P(X)P(Y))。
   由 KL 散度非负（Gibbs 不等式）推出。需要联合分布归一化（和为 1）。-/

namespace MutualReference14

open Real

/-- 核心引理：p·ln(p/(a·b)) ≥ p − a·b，对 p,a,b > 0。-/
theorem kl_pair (p a b : ℝ) (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    p * Real.log (p / (a * b)) ≥ p - a * b := by
  have hab : 0 < a * b := mul_pos ha hb
  have hlog : Real.log (p / (a * b)) ≥ 1 - (a * b) / p := by
    have h := Real.log_le_sub_one_of_pos (div_pos hab hp)
    have hdiv : Real.log (p / (a * b)) = - Real.log (a * b / p) := by
      rw [Real.log_div hp.ne' hab.ne']
      rw [Real.log_div hab.ne' hp.ne']
      ring
    rw [hdiv]
    linarith
  have hmul := mul_le_mul_of_nonneg_left hlog (le_of_lt hp)
  field_simp [hp.ne'] at hmul
  ring_nf at hmul ⊢
  exact hmul

/-- 互信息非负（2×2 分布）：I(X;Y) = Σ p_ij·ln(p_ij/(p_i·q_j)) ≥ 0，
    联合分布归一化 p11+p12+p21+p22 = 1。-/
theorem mutual_information_nonneg_2x2
    (p11 p12 p21 p22 : ℝ)
    (h11 : 0 < p11) (h12 : 0 < p12) (h21 : 0 < p21) (h22 : 0 < p22)
    (hnorm : p11 + p12 + p21 + p22 = 1) :
    let p1 := p11 + p12
    let p2 := p21 + p22
    let q1 := p11 + p21
    let q2 := p12 + p22
    0 ≤ p11 * Real.log (p11 / (p1 * q1)) + p12 * Real.log (p12 / (p1 * q2))
      + p21 * Real.log (p21 / (p2 * q1)) + p22 * Real.log (p22 / (p2 * q2)) := by
  intro p1 p2 q1 q2
  have hp1 : 0 < p1 := add_pos h11 h12
  have hp2 : 0 < p2 := add_pos h21 h22
  have hq1 : 0 < q1 := add_pos h11 h21
  have hq2 : 0 < q2 := add_pos h12 h22
  have h1 := kl_pair p11 p1 q1 h11 hp1 hq1
  have h2 := kl_pair p12 p1 q2 h12 hp1 hq2
  have h3 := kl_pair p21 p2 q1 h21 hp2 hq1
  have h4 := kl_pair p22 p2 q2 h22 hp2 hq2
  have hsum : (p11 - p1*q1) + (p12 - p1*q2) + (p21 - p2*q1) + (p22 - p2*q2) = 0 := by
    unfold p1 p2 q1 q2
    -- 展开后 = (p11+p12+p21+p22) − (p11+p12+p21+p22)²
    have hh : (p11 + p12 + p21 + p22) - (p11 + p12 + p21 + p22) ^ 2 = 0 := by
      rw [hnorm]
      norm_num
    nlinarith
  linarith

end MutualReference14
