/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：同频耦合（同频耦合与递归拓扑_20261214）——切=同频，行波=驻波同频
├─ 人话（这个文件证什么）────────────────────────
│ 证明：行波 = 两个同频驻波的耦合（切=分解成同频分量，加轴=耦合回行波）；相位锁定 ⟺ 频率相等（同频=锁相）。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.sin_sub（三角差角公式，行波展开成驻波）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 7：同频 = 切（假设链的铰链，2026-12-18）
   阿余假设：「如何切的，就是同频」。
   数学内核两条：
   (a) 行波 = 两个同频驻波的耦合（切=把一个东西切成两个同频分量）
       sin(kx−ωt) = sin(kx)cos(ωt) − cos(kx)sin(ωt)
       右边两项都是频率 ω 的驻波，同频；耦合（相减）出行波。
   (b) 相位锁定 ⟺ 频率相等（同频 = 相位差恒定）
       两个振子 ω₁t+φ₁ 与 ω₂t+φ₂ 的相位差恒定 ⟺ ω₁=ω₂。
   接 Mathlib 的 Real.sin_sub，不自造。-/

namespace MutualReference4

open Real

-- ============ (a) 行波 = 两个同频驻波耦合 ============

/-- 行波 = 两个同频驻波的耦合。
    左边一个行波（波数 k、频率 ω）；右边两个驻波（空间驻 sin(kx)/cos(kx)，
    时间振 cos(ωt)/sin(ωt)，两者时间频率都是 ω——同频）。-/
theorem traveling_wave_is_coupled_standing_waves (k ω x t : ℝ) :
    Real.sin (k * x - ω * t) =
      Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t) := by
  exact Real.sin_sub (k * x) (ω * t)

/-- 反向：两个同频驻波耦合回一个行波（加轴：两个点耦合成线，33→4）。-/
theorem coupled_standing_waves_form_wave (k ω x t : ℝ) :
    Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t) =
      Real.sin (k * x - ω * t) := by
  rw [Real.sin_sub]

-- ============ (b) 相位锁定 ⟺ 同频 ============

/-- 相位锁定 ⟺ 频率相等（同频）。
    两个振子 ω₁t+φ₁ 与 ω₂t+φ₂ 的相位差恒等于 φ₁−φ₂（锁定）当且仅当 ω₁=ω₂（同频）。-/
theorem phase_lock_iff_same_frequency (ω₁ ω₂ φ₁ φ₂ : ℝ) :
    (∀ t : ℝ, (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = φ₁ - φ₂) ↔ ω₁ = ω₂ := by
  constructor
  · intro h
    have h1 := h 1
    ring_nf at h1
    linarith
  · intro hω
    subst hω
    intro t
    ring

/-- 同频 ⟹ 相位差恒定（锁相的实用方向）。-/
theorem same_frequency_implies_phase_lock (ω φ₁ φ₂ : ℝ) :
    ∀ t : ℝ, (ω * t + φ₁) - (ω * t + φ₂) = φ₁ - φ₂ := by
  intro t
  ring

end MutualReference4
