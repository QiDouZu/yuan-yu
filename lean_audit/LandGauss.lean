/-
┌─ 来源（阿余口径）──────────────
│ 阿余口径：完整理论清单第 53 条「高斯散度定理」DEC 侧面
├─ 人话（证什么）────────────────
│ 证一般维离散 Gauss 散度定理：Σ胞腔散度 = 边界通量（telescoping 求和）。
├─ 参考文献────────────────────
│ Mathlib：Finset.sum_comm / Equiv.piSplitAt / Finset.sum_range_sub
├─ 状态────────────────────────
│ 金级·外部结构互推，exit 0
-/
-- LandGauss.lean — 一般维离散格点 Gauss 散度定理（telescoping 求和）。
-- d 维长方体格点，每轴 i 有 N_i 个胞腔（坐标 0..N_i−1，格点 0..N_i）。
-- 离散散度 divg F(x) = Σ_i [F(x+e_i) − F(x)]；证明 Σ_cells divg F = Σ_∂ F_out。
-- 边界通量 = Σ_i ( Σ_{其余坐标} F(x_i=N_i) − Σ_{其余坐标} F(x_i=0) )。
-- 只用 Mathlib 的 Finset/Fintype 求和与 sum_range_sub；无占位证明，无自定义公理。
import Mathlib

namespace LandGauss

open BigOperators

variable {d : ℕ} {N : Fin d → ℕ}

/-- 胞腔坐标：每轴 i 取 Fin (N i)，即 0..N_i−1。 -/
abbrev Cell (d : ℕ) (N : Fin d → ℕ) : Type := (i : Fin d) → Fin (N i)

/-- 把胞腔坐标嵌入为 ℕ 向量。 -/
def coord (x : Cell d N) : Fin d → ℕ := fun i => (x i).val

/-- 沿轴 i 前进一格的格点向量：x + e_i（ℕ 向量）。 -/
def shift (x : Cell d N) (i : Fin d) : Fin d → ℕ :=
  Function.update (coord x) i ((x i).val + 1)

/-- 离散散度 divg F(x) = Σ_i [F(x+e_i) − F(x)]。 -/
noncomputable def divg (F : (Fin d → ℕ) → ℤ) (x : Cell d N) : ℤ :=
  ∑ i : Fin d, (F (shift x i) - F (coord x))

/-- 边界点向量：轴 i 取 t，其余轴 j 取 y 的坐标。 -/
def faceVec (i : Fin d)
    (y : (j : {j : Fin d // j ≠ i}) → Fin (N j)) (t : ℕ) : Fin d → ℕ :=
  fun j => if h : j = i then t else (y ⟨j, h⟩).val

/-- 边界外通量：Σ_i [ Σ_{x_i=N_i} F − Σ_{x_i=0} F ]（外围求和遍历其余坐标）。 -/
noncomputable def boundary (F : (Fin d → ℕ) → ℤ) : ℤ :=
  ∑ i : Fin d,
    ((∑ y : (j : {j : Fin d // j ≠ i}) → Fin (N j), F (faceVec i y (N i)))
     - (∑ y : (j : {j : Fin d // j ≠ i}) → Fin (N j), F (faceVec i y 0)))

/-- 关键引理：胞腔经 piSplitAt 拆分后，coord 就是 faceVec 取 k。 -/
lemma coord_symm_split (i : Fin d)
    (p : Fin (N i) × ((j : {j : Fin d // j ≠ i}) → Fin (N j))) :
    coord ((Equiv.piSplitAt i (fun j => Fin (N j))).symm p) = faceVec i p.2 p.1.val := by
  funext j
  by_cases h : j = i
  · subst h
    simp [coord, faceVec, Equiv.piSplitAt]
  · simp [coord, faceVec, Equiv.piSplitAt, h]

/-- 关键引理：拆分后 shift 就是 faceVec 取 k+1。 -/
lemma shift_symm_split (i : Fin d)
    (p : Fin (N i) × ((j : {j : Fin d // j ≠ i}) → Fin (N j))) :
    shift ((Equiv.piSplitAt i (fun j => Fin (N j))).symm p) i
      = faceVec i p.2 (p.1.val + 1) := by
  funext j
  by_cases h : j = i
  · subst h
    simp [shift, faceVec, Equiv.piSplitAt]
  · simp [shift, coord, faceVec, Equiv.piSplitAt, Function.update, h]

/-- 单轴求和望远镜：Σ_{k<N} [F(face k+1) − F(face k)] = F(face N) − F(face 0)。 -/
lemma telescope_axis (i : Fin d)
    (y : (j : {j : Fin d // j ≠ i}) → Fin (N j)) (F : (Fin d → ℕ) → ℤ) :
    (∑ k : Fin (N i), (F (faceVec i y (k.val + 1)) - F (faceVec i y k.val)))
      = F (faceVec i y (N i)) - F (faceVec i y 0) := by
  rw [Fin.sum_univ_eq_sum_range (fun k => F (faceVec i y (k + 1)) - F (faceVec i y k)) (N i)]
  rw [Finset.sum_range_sub (fun k => F (faceVec i y k))]

/-- 主定理（一般维离散 Gauss 散度定理）：
    Σ_{胞腔} divg F = Σ_i [ Σ_{x_i=N_i} F − Σ_{x_i=0} F ] = boundary F。 -/
theorem sum_divg_eq_boundary (F : (Fin d → ℕ) → ℤ) :
    (∑ x : Cell d N, divg F x) = @boundary d N F := by
  unfold divg boundary
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro i _
  have hsplit :
      (∑ x : Cell d N, (F (shift x i) - F (coord x)))
        = ∑ p : Fin (N i) × ((j : {j : Fin d // j ≠ i}) → Fin (N j)),
            (F (shift ((Equiv.piSplitAt i (fun j => Fin (N j))).symm p) i)
             - F (coord ((Equiv.piSplitAt i (fun j => Fin (N j))).symm p))) := by
    exact (Equiv.sum_comp (Equiv.piSplitAt i (fun j => Fin (N j))).symm
      (fun x : Cell d N =>
        (F (shift x i) - F (coord x)))).symm
  rw [hsplit, Fintype.sum_prod_type]
  simp_rw [shift_symm_split, coord_symm_split]
  rw [Finset.sum_comm]
  rw [Finset.sum_congr rfl (fun y _ => telescope_axis i y F)]
  rw [Finset.sum_sub_distrib]

end LandGauss
