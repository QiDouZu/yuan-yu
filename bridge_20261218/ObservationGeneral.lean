/-
ObservationGeneral · L1 观察论一般化（Hilbert 空间正交投影版 · 2026-12-18）

理论推导（人读）：
  toy 的 unifiedObservation : ℝ → ℝ → ℝ := external 只「读外部、丢自身」的最简形式。
  这里一般化到实 Hilbert 空间 E 的正交投影：
    obsProj U x := (U.starProjection x : E)   —— 读数 = x 在观测子空间 U 上的正交投影（「外部」分量）。
    自项 = x − obsProj U x ∈ Uᗮ（正交补分量）。
  定理（每条只用本身假设）：
  1. obsProj_eq_zero_of_mem_orthogonal：w ∈ Uᗮ ⇒ obsProj U w = 0。
  2. obsProj_add_mem_orthogonal：w ∈ Uᗮ ⇒ obsProj U (x + w) = obsProj U x。  —— 加任意自项，读数不变（自项不可见，一般维）
  3. obsProj_self_decomp：x = obsProj U x + (x − obsProj U x) 且 self ∈ Uᗮ。   —— 自身项就是正交补分量，被投影丢掉
  4. obsProj_self_loss_ne_zero：x ∉ U ⇒ x − obsProj U x ≠ 0。              —— 真的丢了非零自身
  5. obsProj_noninjective：Uᗮ 存在非零元 ⇒ ∃ x y, x ≠ y ∧ obsProj U x = obsProj U y。 —— 读数非单射，一类不可恢复
  6. obsProj_chain_general：以上合并（一般维观察论链的联合陈述）。

边界：实 Hilbert 完备内积空间；U 带 HasOrthogonalProjection（完备空间自动有实例）。
      不涉及 ω_self 的动力学（ω_self 一般定义仍待 GR 四速）；不比 toy 声称的更多。
      编译 exit 0 才算数。新文件，不在 lean_audit 279 台账内，不改 MetaModel.lean。
-/
import Mathlib

open scoped InnerProductSpace

namespace ObservationGeneral

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]

/-- 观测读数：到子空间 U 的正交投影（一般 Hilbert 版本；「外部」分量）。 -/
noncomputable def obsProj (U : Submodule ℝ E) [U.HasOrthogonalProjection] (x : E) : E :=
  (U.starProjection x : E)

/-- 正交补分量在读数里不可见：w ∈ Uᗮ ⇒ obsProj U w = 0。 -/
theorem obsProj_eq_zero_of_mem_orthogonal (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    {w : E} (hw : w ∈ Uᗮ) : obsProj U w = 0 := by
  have h : U.starProjection w = 0 := U.starProjection_apply_eq_zero_iff.mpr hw
  simpa [obsProj] using h

/-- 自项不可见（一般维）：给 x 加任意正交补分量 w，读数不变。 -/
theorem obsProj_add_mem_orthogonal (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    (x w : E) (hw : w ∈ Uᗮ) : obsProj U (x + w) = obsProj U x := by
  have hw0 : U.starProjection w = 0 := U.starProjection_apply_eq_zero_iff.mpr hw
  simp [obsProj, map_add, hw0]

/-- 分解：x = 读数 + 自项，且自项在 Uᗮ。 -/
theorem obsProj_self_decomp (U : Submodule ℝ E) [U.HasOrthogonalProjection] (x : E) :
    obsProj U x + (x - obsProj U x) = x ∧ x - obsProj U x ∈ Uᗮ := by
  constructor
  · simp [obsProj]
  · exact U.sub_starProjection_mem_orthogonal x

/-- 真丢自身：x ∉ U ⇒ 自项分量非零。 -/
theorem obsProj_self_loss_ne_zero (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    (x : E) (hx : x ∉ U) : x - obsProj U x ≠ 0 := by
  intro h
  apply hx
  have hxeq : x = obsProj U x := (sub_eq_zero.mp h)
  rw [hxeq]
  exact U.starProjection_apply_mem x

/-- 读数非单射（一般维）：Uᗮ 有非零元 ⇒ 存在两个不同状态同读数。 -/
theorem obsProj_noninjective (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    (h : ∃ z ∈ Uᗮ, z ≠ 0) :
    ∃ x y : E, x ≠ y ∧ obsProj U x = obsProj U y := by
  obtain ⟨z, hz, hz0⟩ := h
  refine ⟨z, 0, hz0, ?_⟩
  simp [obsProj, U.starProjection_apply_eq_zero_iff.mpr hz]

/-- 错认（一般维）：把读数（obsProj）直接当成整个状态/自身估计。 -/
noncomputable def misEstimate (U : Submodule ℝ E) [U.HasOrthogonalProjection] (x : E) : E :=
  obsProj U x

/-- 错认的读数再投影仍是它自己（把读数当状态，读不出被丢的自项）。 -/
theorem misEstimate_fixes_reading (U : Submodule ℝ E) [U.HasOrthogonalProjection] (x : E) :
    obsProj U (misEstimate U x) = misEstimate U x := by
  have hmem : misEstimate U x ∈ U := by
    simpa [misEstimate, obsProj] using U.starProjection_apply_mem x
  have hfix : U.starProjection (misEstimate U x) = misEstimate U x := U.starProjection_eq_self_iff.mpr hmem
  simpa [obsProj] using hfix

/-- 错认是错的：x ∉ U（有被丢的正交补自项）时，把读数当状态 ≠ 真状态。 -/
theorem misEstimate_wrong (U : Submodule ℝ E) [U.HasOrthogonalProjection] (x : E) (hx : x ∉ U) :
    misEstimate U x ≠ x := by
  intro h
  have hsp : U.starProjection x = x := by simpa [misEstimate, obsProj] using h
  exact hx (U.starProjection_eq_self_iff.mp hsp)

/-- 观察论链一般化（Hilbert 版本联合陈述）：
    自项不可见 ∧ 读数非单射 ∧ 存在非零自项被丢。 -/
theorem obsProj_chain_general (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    (h : ∃ z ∈ Uᗮ, z ≠ 0) :
    (∀ x w : E, w ∈ Uᗮ → obsProj U (x + w) = obsProj U x) ∧
    (∃ x y : E, x ≠ y ∧ obsProj U x = obsProj U y) ∧
    (∃ x : E, x - obsProj U x ≠ 0) := by
  refine ⟨fun x w hw => obsProj_add_mem_orthogonal U x w hw, obsProj_noninjective U h, ?_⟩
  obtain ⟨z, hz, hz0⟩ := h
  refine ⟨z, ?_⟩
  have hzproj : obsProj U z = 0 := obsProj_eq_zero_of_mem_orthogonal U hz
  rw [hzproj, sub_zero]
  exact hz0

end ObservationGeneral
