/-
BridgeObserver · 观测者自判最小模型（PROOF_ROUTE §5 执行 · 事后验证）

理论推导（人读）——
假设背景（模型 M 的定义性假设，不是定理）：
 A1 状态 = (ω_s 自身频率, ω_e 外部频率, φ_s, φ_e : ℝ)；线性相位 θ_s(t)=ω_s t+φ_s, θ_e(t)=ω_e t+φ_e。
 A2 自项不可见：观测者只能读外部相位 reading(t)=θ_e(t)（模型构造性假设，对应口径「只通过外部流动光推测自身」）。
 A3 正确自判：保留 ω_s；相对相位 trueRel(t)=θ_e(t)−θ_s(t)。
 A4 错认自判 Φ_mis：把外部频率当自身频率（ω_s←ω_e），估计自身相位 θ̂_s(t)=ω_e t+φ_s；misRel(t)=θ_e(t)−θ̂_s(t)。
 来源：PROOF_ROUTE_猜想严谨化.md:63-69 最小可执行模型；CAUSAL_观测者自判_二类先于一类.md:7-18 因果序；总账 U1/U2。
推导步骤：
 1. trueRel(t)=(ω_e−ω_s)t+(φ_e−φ_s)（代数展开）——真实相对漂移由频率差驱动（MR10:48 同式）。
 2. misRel(t)=φ_e−φ_s（常数）——错认后相对漂移消失：观测者「看不到差」（二类：把外部当自身时间）。
 3. misRel≡trueRel ⟺ ω_e=ω_s：错认读数与真实一致当且仅当真同频（取 t=1 比较即得；非平凡 iff）。
 4. reading 非单射：s₁=(0,1,0,0) 与 s₂=(1,1,0,0) 外部读数逐 t 相同但 ω_s 不同——只凭外部读数不可恢复自身项（一类：不可恢复等价类，V2 P_cannot_recover 的观测者版）。
 5. 链：若 ω_e≠ω_s 且错认，则 (a) misRel 恒常数而 trueRel 在 t=1 非常数（漂移被隐藏），且 (b) reading 非单射（自身项不可恢复）。这是「二类（错认/丢自身项）→ 一类（读数不可恢复）」在模型 M 内的蕴含。
得到什么：在 M 内，错认隐藏真实漂移且外部读数丢失 ω_s；二类→一类的有限维蕴含被 Lean 验证。
得不到什么：一般 ω_self/Φ 的定义（A4 是特定选择）；自项不可见是假设不是定理；高维 H/误差率/无穷逼近未做；不声称口径全链已证（U2 一般形式仍开放）。
连接类型：第3类共享交集模型（线性相位+外部读数+频率替换）；把 CAUSAL 因果序写成模型内定理，不是命名。
落地：编译 exit 0 才算数。新文件，不在 279 台账内。
-/
import Mathlib

namespace BridgeObserver

structure ObsState where
  ωs : ℝ
  ωe : ℝ
  φs : ℝ
  φe : ℝ

def reading (s : ObsState) (t : ℝ) : ℝ := s.ωe * t + s.φe
def trueRel (s : ObsState) (t : ℝ) : ℝ := (s.ωe * t + s.φe) - (s.ωs * t + s.φs)
def misRel (s : ObsState) (t : ℝ) : ℝ := (s.ωe * t + s.φe) - (s.ωe * t + s.φs)

theorem trueRel_drift (s : ObsState) (t : ℝ) :
    trueRel s t = (s.ωe - s.ωs) * t + (s.φe - s.φs) := by
  unfold trueRel; ring

theorem misRel_no_drift (s : ObsState) (t : ℝ) : misRel s t = s.φe - s.φs := by
  unfold misRel; ring

theorem mis_iff_same (s : ObsState) :
    (∀ t, misRel s t = trueRel s t) ↔ s.ωe = s.ωs := by
  constructor
  · intro h
    have h1 := h 1
    simp only [misRel, trueRel] at h1
    linarith
  · intro h t
    simp only [misRel, trueRel, h]

theorem reading_noninjective :
    ∃ s₁ s₂ : ObsState, s₁ ≠ s₂ ∧ ∀ t, reading s₁ t = reading s₂ t := by
  refine ⟨⟨0, 1, 0, 0⟩, ⟨1, 1, 0, 0⟩, ?_, ?_⟩
  · intro h
    have hω := congrArg ObsState.ωs h
    norm_num at hω
  · intro t
    rfl

/- 二类→一类 模型内蕴含：错认且异频 ⇒ 漂移被隐藏 ∧ 自身项不可恢复。 -/
theorem mis_hides_drift_and_loses_self (s : ObsState) (h : s.ωe ≠ s.ωs) :
    (∀ t, misRel s t = s.φe - s.φs) ∧
    (∃ t, trueRel s t ≠ s.φe - s.φs) ∧
    (∃ s₁ s₂ : ObsState, s₁ ≠ s₂ ∧ ∀ t, reading s₁ t = reading s₂ t) := by
  refine ⟨misRel_no_drift s, ?_, reading_noninjective⟩
  use 1
  rw [trueRel_drift]
  intro heq
  apply h
  linarith

end BridgeObserver