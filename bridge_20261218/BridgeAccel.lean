/-
BridgeAccel · 加速观测者频率读数（Unruh 接口 toy · 事后验证）

理论推导（人读）——
假设背景：
 A1 1+1 平直闵氏，c=1；观测者匀固有加速 a（常数），固有时 τ。
 A2 瞬时共动惯性系读法：每个 τ 用快度 u=aτ 的 Lorentz boost 读外部光信号（光like k=ω）。
 A3 双曲运动世界线：t(τ)=sinh(aτ)/a, x(τ)=cosh(aτ)/a（a≠0）。
 外部锚点：Unruh 1976 / Crispino 2008 综述（加速观测者读数依赖参考系）；V4_RelativeFrequency.lean:43-65（boost 与 exp Doppler）。
 注意：本 toy 只做「读数依赖自身推动」的运动学接口；Unruh 温度 T=aℏ/(2πckB) 需 QFT/Bogoliubov，是外部条件性结果，不在此推导。
推导步骤：
 1. 读数 reading(a,τ,ω₀)=boostW(aτ,ω₀,ω₀)=ω₀(cosh aτ−sinh aτ)=ω₀·exp(−aτ)（Real.cosh_sub_sinh；V4:61 同式）。
 2.  cocycle：reading(a,τ₁,reading(a,τ₂,ω₀))=reading(a,τ₁+τ₂,ω₀)（exp 加法同态 Real.exp_add）——自身推动历史按固有时累积，读数按 exp 同态演化。
 3. τ=0 读数=ω₀（exp 0=1）：未推动时读数即源频率。
 4. 世界线不变量 x(τ)²−t(τ)²=1/a²（cosh²−sinh²=1）：匀加速世界线是双曲线，a 是自身推动参数。
得到什么：在 A1-A3 下，观测者自身推动（a）按固有时指数改变频率读数，且满足群同态；「读数依赖观测者自身运动状态」被 Lean 验证。
得不到什么：Unruh 温度/热谱（需 QFT、ℏ、kB、Bogoliubov）；非匀加速/曲率；ω_self 的一般定义（此处 a 是模型参数，不是从自模型推出的）。
连接类型：第3类共享交集模型（平直+瞬时惯性系+光信号）；接口到口径「观察者借频率看/自身推动」，不是 Unruh 定理的证明。
落地：编译 exit 0 才算数。新文件，不在 279 台账内。
-/
import Mathlib

namespace BridgeAccel

noncomputable def boostW (u w k : ℝ) : ℝ := Real.cosh u * w - Real.sinh u * k
noncomputable def reading (a τ ω₀ : ℝ) : ℝ := boostW (a * τ) ω₀ ω₀

theorem reading_exp (a τ ω₀ : ℝ) : reading a τ ω₀ = ω₀ * Real.exp (-(a * τ)) := by
  calc reading a τ ω₀ = ω₀ * (Real.cosh (a*τ) - Real.sinh (a*τ)) := by
        unfold reading boostW; ring
    _ = ω₀ * Real.exp (-(a*τ)) := by rw [Real.cosh_sub_sinh]

theorem reading_flow (a τ₁ τ₂ ω₀ : ℝ) :
    reading a τ₁ (reading a τ₂ ω₀) = reading a (τ₁ + τ₂) ω₀ := by
  calc reading a τ₁ (reading a τ₂ ω₀)
      = (ω₀ * Real.exp (-(a*τ₂))) * Real.exp (-(a*τ₁)) := by rw [reading_exp, reading_exp]
    _ = ω₀ * (Real.exp (-(a*τ₂)) * Real.exp (-(a*τ₁))) := by ring
    _ = ω₀ * Real.exp (-(a*τ₂) + -(a*τ₁)) := by rw [Real.exp_add]
    _ = reading a (τ₁ + τ₂) ω₀ := by
        rw [reading_exp, show -(a*τ₂) + -(a*τ₁) = -(a*(τ₁+τ₂)) by ring]

theorem reading_zero (a ω₀ : ℝ) : reading a 0 ω₀ = ω₀ := by
  rw [reading_exp, mul_zero, neg_zero, Real.exp_zero, mul_one]

noncomputable def tOf (a τ : ℝ) : ℝ := Real.sinh (a * τ) / a
noncomputable def xOf (a τ : ℝ) : ℝ := Real.cosh (a * τ) / a

theorem worldline_invariant (a τ : ℝ) (ha : a ≠ 0) :
    xOf a τ ^ 2 - tOf a τ ^ 2 = 1 / a ^ 2 := by
  calc xOf a τ ^ 2 - tOf a τ ^ 2
      = (Real.cosh (a*τ) ^ 2 - Real.sinh (a*τ) ^ 2) / a ^ 2 := by
        unfold xOf tOf; field_simp [ha]
    _ = 1 / a ^ 2 := by rw [Real.cosh_sq_sub_sinh_sq]

end BridgeAccel