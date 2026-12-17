/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：切三方向（cut_threeway.json，耦合不丢/相对关系换帧不变/投影丢相对）+ 相对论三侧面
├─ 人话（这个文件证什么）────────────────────────
│ 证明：速度合成 compose = 双曲正切加法（半快度 rapidity 可加）；Doppler 因子 = exp 同态；Born 保范 = Euler 四平方恒等式。三处独立学科互指。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.sinh_add / Real.cosh_add / Real.tanh_eq_sinh_div_cosh（双曲加法）；Real.exp_add（指数同态）；Quaternion.normSq（四元数范数乘法同态）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 = 外部结构互相推导（重新严谨推导，2026-12-18）
   判据：每个命题接 Mathlib 已有结构，不自造定义冒充、不用 rfl 重言式。
   互指 1：相对论速度合成 compose = 双曲正切加法（rapidity 可加）——相对论 ↔ 双曲几何
   互指 2：Doppler 因子 = exp 同态（速度合成群 → 乘法群）——相对论 ↔ 指数/复分析
   互指 3：Born 保范 = 四元数范数乘法同态（Euler 四平方恒等式）——QM ↔ 代数
-/

namespace MutualReference

open Real

-- ============ 互指 1：速度合成 = tanh 加法 ============

/-- 双曲正切加法公式：tanh(u+v) = (tanh u + tanh v)/(1 + tanh u tanh v)。
    从 Mathlib 的 sinh_add / cosh_add 推导，接已有结构。-/
theorem tanh_add_real (u v : ℝ) :
    Real.tanh (u + v) = (Real.tanh u + Real.tanh v) / (1 + Real.tanh u * Real.tanh v) := by
  rw [Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh]
  rw [Real.sinh_add, Real.cosh_add]
  have hcu : Real.cosh u ≠ 0 := (Real.cosh_pos u).ne'
  have hcv : Real.cosh v ≠ 0 := (Real.cosh_pos v).ne'
  field_simp [hcu, hcv]

/-- 相对论速度合成（速度/光速比值；半快度 rapidity 的 tanh）。-/
noncomputable def compose (t s : ℝ) : ℝ := (t + s) / (1 + t * s)

/-- 互指 1 主定理：速度合成 = rapidity 的 tanh 加法。
    compose (tanh u) (tanh v) = tanh (u + v)。
    即：相对论 Lorentz boost 合成，就是双曲几何 tanh 加法——两个外部结构互指。-/
theorem compose_tanh (u v : ℝ) :
    compose (Real.tanh u) (Real.tanh v) = Real.tanh (u + v) := by
  unfold compose
  rw [tanh_add_real]

/-- 半快度可加：artanh (compose (tanh u) (tanh v)) = u + v。-/
theorem rapidity_additive (u v : ℝ) :
    Real.artanh (compose (Real.tanh u) (Real.tanh v)) = u + v := by
  rw [compose_tanh]
  rw [Real.artanh_tanh]

-- ============ 互指 2：Doppler 因子 = exp 同态 ============

/-- Doppler 因子：k(t) = exp(artanh t)。Mathlib exp_artanh 给出它 = √((1+t)/(1-t))。-/
noncomputable def doppler (t : ℝ) : ℝ := Real.exp (Real.artanh t)

/-- 互指 2 主定理：Doppler 因子是速度合成群到乘法群的同态。
    k(compose t s) = k t · k s，在速度不超光速（|t|,|s|<1）条件下。-/
theorem doppler_hom (t s : ℝ)
    (ht : t ∈ Set.Ioo (-1) 1) (hs : s ∈ Set.Ioo (-1) 1) :
    doppler (compose t s) = doppler t * doppler s := by
  unfold doppler
  have hcompose : compose t s = Real.tanh (Real.artanh t + Real.artanh s) := by
    have h1 := compose_tanh (Real.artanh t) (Real.artanh s)
    rw [Real.tanh_artanh ht, Real.tanh_artanh hs] at h1
    exact h1
  rw [hcompose]
  rw [Real.artanh_tanh]
  rw [Real.exp_add]

-- ============ 互指 3：Born 保范 = 四元数范数同态 ============

/-- 互指 3 主定理：Born 规则 ‖z‖² 保乘 = 四元数范数的乘法同态。
    这是 Euler 四平方恒等式（Brahmagupta–Fibonacci 恒等式的四维推广）。
    Mathlib 里 Quaternion.normSq 已是乘法同态，直接接，不自造。-/
theorem born_norm_mul (a b : Quaternion ℚ) :
    Quaternion.normSq (a * b) = Quaternion.normSq a * Quaternion.normSq b := by
  exact map_mul Quaternion.normSq a b

end MutualReference
