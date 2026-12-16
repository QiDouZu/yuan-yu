import Mathlib

/-!
# 元语统合（Mathlib 标准形式）· YuanYuUnified

本文件把 frozen 口径里能在 Mathlib 中落地的部分逐条形式化。只使用 Mathlib 已有名字：
* `SimplicialObject`、`SimplicialObject.σ`（degeneracy map，升一维）、
  `SimplicialObject.δ`（face map，降一维）、`SimplicialObject.δ_comp_σ_self`;
* `AlgebraicTopology.AlternatingFaceMapComplex.objD`（面映射交替和 = 边界）、
  `.d_squared`、`HomologicalComplex.d_comp_d`;
* `LinearMap.IsProj`、`IsIdempotentElem`（幂等 = 投影）;
* `Set.Icc`、`Finset.powersetCard`、`Finset.card_powersetCard`。

说明：frozen 里的『切』是总纲公设，不是 Mathlib 的单一对象；它在不同侧面的可检验内容
分别是下面的 SimplicialObject 面/退化映射、线性投影、以及 ℚ 上的区间半径序列 E_n。
本文件不证明『切是唯一原语』这类哲学命题。
-/

open CategoryTheory
open Opposite
open AlgebraicTopology
open scoped Simplicial

namespace YuanYuUnified

/-! ## 一、SimplicialObject：加一维（退化 σ）与降一维（面 δ） -/

section Simplicial

variable {C : Type*} [Category C]

/-- 退化映射 σ 接面映射 δ = 恒等：δ ∘ σ = id。
Mathlib 名 `SimplicialObject.δ_comp_σ_self`：`X.σ i ≫ X.δ i.castSucc = 𝟙 (X _⦋n⦌)`。
这是『升一维（加轴）后再降一维（减轴）不丢信息』的 SimplicialObject 形式：σ 有左逆 δ。 -/
theorem sigma_comp_delta (X : SimplicialObject C) (n : ℕ) (i : Fin (n + 1)) :
    X.σ i ≫ X.δ i.castSucc = 𝟙 (X _⦋n⦌) :=
  SimplicialObject.δ_comp_σ_self X

/-- 推论：σ i 是单态（split mono）：若 a ≫ σ i = b ≫ σ i 则 a = b。
即从低维看，升一维（加轴）不丢信息。 -/
theorem sigma_mono (X : SimplicialObject C) {n : ℕ} (i : Fin (n + 1))
    {Y : C} {a b : Y ⟶ X _⦋n⦌} (h : a ≫ X.σ i = b ≫ X.σ i) : a = b := by
  have hs : X.σ i ≫ X.δ i.castSucc = 𝟙 (X _⦋n⦌) := SimplicialObject.δ_comp_σ_self X
  calc
    a = a ≫ 𝟙 (X _⦋n⦌) := (Category.comp_id a).symm
    _ = a ≫ (X.σ i ≫ X.δ i.castSucc) := by rw [hs]
    _ = (a ≫ X.σ i) ≫ X.δ i.castSucc := (Category.assoc _ _ _).symm
    _ = (b ≫ X.σ i) ≫ X.δ i.castSucc := by rw [h]
    _ = b ≫ (X.σ i ≫ X.δ i.castSucc) := Category.assoc _ _ _
    _ = b ≫ 𝟙 (X _⦋n⦌) := by rw [hs]
    _ = b := Category.comp_id b

/-- 交替面映射复形的微分是面映射的交替和（Mathlib 定义）。 -/
theorem alternating_d_eq (X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) :
    (AlgebraicTopology.AlternatingFaceMapComplex.obj X).d (n + 1) n =
      ∑ i : Fin (n + 2), (-1 : ℤ) ^ (i : ℕ) • X.δ i :=
  AlgebraicTopology.AlternatingFaceMapComplex.obj_d_eq X n

/-- ∂² = 0：交替面映射复形是链复形（Mathlib `AlternatingFaceMapComplex.d_squared`）。 -/
theorem alternating_d_squared (X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) :
    AlgebraicTopology.AlternatingFaceMapComplex.objD X (n + 1) ≫
      AlgebraicTopology.AlternatingFaceMapComplex.objD X n = 0 :=
  AlgebraicTopology.AlternatingFaceMapComplex.d_squared X n

/-- 链复形公理 `d² = 0` 的 `ChainComplex` 版本（Mathlib `HomologicalComplex.d_comp_d`）。 -/
theorem chain_d_comp_d (X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) :
    (AlgebraicTopology.AlternatingFaceMapComplex.obj X).d (n + 2) (n + 1) ≫
      (AlgebraicTopology.AlternatingFaceMapComplex.obj X).d (n + 1) n = 0 := by
  exact HomologicalComplex.d_comp_d _ (n + 2) (n + 1) n

/-- 同调（Mathlib `HomologicalComplex.homology`）：这里只是命名，不是新结构。 -/
noncomputable def simplicialHomology (X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) : ModuleCat ℚ :=
  (AlgebraicTopology.AlternatingFaceMapComplex.obj X).homology n

end Simplicial

/-! ## 二、Δ[1] 上的有损面映射：δ₀ 非单射，因此不存在左逆 -/

section DeltaOne

/-- Δ[1] 的非退化 1-单纯形（边 0→1）。 -/
def edge01 : (Δ[1] : SSet) _⦋1⦌ := SSet.stdSimplex.edge 1 0 1 (by decide)

/-- Δ[1] 在顶点 1 处的退化 1-单纯形。 -/
def edge11 : (Δ[1] : SSet) _⦋1⦌ := SSet.stdSimplex.edge 1 1 1 (by decide)

theorem edge01_zero : (edge01 : Fin 2 → Fin 2) 0 = 0 := by
  simp [edge01, SSet.stdSimplex.edge]

theorem edge01_one : (edge01 : Fin 2 → Fin 2) 1 = 1 := by
  simp [edge01, SSet.stdSimplex.edge]

theorem edge11_zero : (edge11 : Fin 2 → Fin 2) 0 = 1 := by
  simp [edge11, SSet.stdSimplex.edge]

theorem edge11_one : (edge11 : Fin 2 → Fin 2) 1 = 1 := by
  simp [edge11, SSet.stdSimplex.edge]

theorem edge01_ne_edge11 : edge01 ≠ edge11 := by
  intro h
  have h0 := congrFun (congrArg (fun x : (Δ[1] : SSet) _⦋1⦌ => (x : Fin 2 → Fin 2)) h) 0
  simp [edge01_zero, edge11_zero] at h0

/-- δ₀（去掉第 0 个顶点的面映射）把两条不同的 1-单纯形送到同一顶点：δ₀ 不是单射。 -/
theorem delta_zero_not_injective : ¬ Function.Injective ((Δ[1] : SSet).δ (0 : Fin 2)) := by
  intro hinj
  apply edge01_ne_edge11
  apply hinj
  ext j
  fin_cases j
  simp [SSet.stdSimplex.δ_apply, edge01, edge11, SSet.stdSimplex.edge]

/-- 一般事实：非单射映射没有左逆（若 g ∘ f = id 则 f 单射）。 -/
theorem not_leftInverse_of_not_injective {α β : Type*} (f : α → β)
    (hf : ¬ Function.Injective f) : ¬ ∃ g : β → α, ∀ y, g (f y) = y := by
  rintro ⟨g, hg⟩
  apply hf
  intro x y hxy
  calc x = g (f x) := (hg x).symm
    _ = g (f y) := by rw [hxy]
    _ = y := hg y

/-- δ₀ 没有左逆：丢掉的相对信息不能由任何『升维』统一补回。 -/
theorem delta_zero_not_leftInvertible :
    ¬ ∃ g : (Δ[1] : SSet) _⦋0⦌ → (Δ[1] : SSet) _⦋1⦌,
      ∀ y : (Δ[1] : SSet) _⦋1⦌, g (((Δ[1] : SSet).δ (0 : Fin 2)) y) = y :=
  not_leftInverse_of_not_injective _ delta_zero_not_injective

/-- 以 σ₀ 为候选左逆也不成立：δ₀ ≫ σ₀ ≠ id。即『升维后再投影』不回到原 1-单纯形。 -/
theorem delta_zero_comp_sigma_zero_ne_id :
    (Δ[1] : SSet).δ (0 : Fin 2) ≫ (Δ[1] : SSet).σ (0 : Fin 1) ≠ 𝟙 ((Δ[1] : SSet) _⦋1⦌) := by
  intro h
  apply delta_zero_not_leftInvertible
  refine ⟨fun v => (Δ[1] : SSet).σ (0 : Fin 1) v, ?_⟩
  intro y
  have hy : ((Δ[1] : SSet).δ (0 : Fin 2) ≫ (Δ[1] : SSet).σ (0 : Fin 1)) y = y := by
    rw [h]
    rfl
  simpa using hy

end DeltaOne

/-! ## 三、标准 n-单纯形的 k 维面数 = C(n+1, k+1)（组合计数，Finset） -/

section FaceCount

/-- 顶点集 Fin (n+1) 的 (k+1)-元子集个数 = C(n+1, k+1)。
说明：这是组合事实（Mathlib `Finset.card_powersetCard`），不是 Mathlib 的『面』定义；
『n-单纯形有 C(n+1,k+1) 个 k 维面』是它的组合解释。 -/
theorem simplex_face_count (n k : ℕ) :
    (Finset.powersetCard (k + 1) (Finset.univ : Finset (Fin (n + 1)))).card =
      Nat.choose (n + 1) (k + 1) := by
  simp [Finset.card_powersetCard]

end FaceCount

/-! ## 四、线性平均投影：参照物 = 投影读数、不变量 = 投影不动点、损失和为零 -/

section MeanProjection

/-- n 个坐标的算术平均。 -/
noncomputable def avg {n : ℕ} (y : Fin n → ℚ) : ℚ := (∑ i, y i) / (n : ℚ)

/-- 平均投影（`LinearMap.IsProj` 意义下的投影，下面 `meanLin_isProj` 证明）。 -/
noncomputable def meanProj {n : ℕ} (y : Fin n → ℚ) : Fin n → ℚ := fun _ => avg y

/-- 常值向量（投影的截面). -/
noncomputable def constVec {n : ℕ} (c : ℚ) : Fin n → ℚ := fun _ => c

theorem avg_const {n : ℕ} (hn : n ≠ 0) (c : ℚ) : avg (constVec (n := n) c) = c := by
  simp [avg, constVec, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn
  field_simp

/-- π ∘ π = π：平均投影幂等（`IsIdempotentElem`）。 -/
theorem meanProj_idem {n : ℕ} (hn : n ≠ 0) (y : Fin n → ℚ) :
    meanProj (meanProj y) = meanProj y := by
  funext i
  exact avg_const hn (avg y)

/-- 投影的不动点恰好是常值向量（= 截面 `constVec` 的像）。参照物读数 = 不动点。 -/
theorem meanProj_fixed_iff {n : ℕ} (hn : n ≠ 0) (y : Fin n → ℚ) :
    meanProj y = y ↔ ∃ c, y = constVec (n := n) c := by
  constructor
  · intro h
    exact ⟨avg y, by funext i; exact (congrFun h i).symm⟩
  · rintro ⟨c, rfl⟩
    funext i
    exact avg_const hn c

theorem sum_avg_eq {n : ℕ} (hn : n ≠ 0) (y : Fin n → ℚ) :
    ∑ i, y i = (n : ℚ) * avg y := by
  rw [avg]
  have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn
  field_simp

/-- 残差（损失）分量之和为零。 -/
theorem sum_sub_avg {n : ℕ} (hn : n ≠ 0) (y : Fin n → ℚ) :
    ∑ i, (y i - avg y) = 0 := by
  rw [Finset.sum_sub_distrib, sum_avg_eq hn]
  simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]

/-- 勾股分解：‖y‖² = n·(avg y)² + ‖y − avg·1‖²。
投影保留常值方向（绝对侧），残差（相对侧）与之正交。 -/
theorem variance_decomposition {n : ℕ} (hn : n ≠ 0) (y : Fin n → ℚ) :
    ∑ i, (y i)^2 = (n : ℚ) * (avg y)^2 + ∑ i, (y i - avg y)^2 := by
  have hsum : ∑ i, y i = (n : ℚ) * avg y := sum_avg_eq hn y
  have hexp : ∀ i, (y i - avg y)^2 = y i ^2 - 2*(avg y)*y i + (avg y)^2 := by
    intro i; ring
  simp only [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hsum]
  ring

/-- 残差平方和（损失量）非负。 -/
theorem variance_loss_nonneg {n : ℕ} (y : Fin n → ℚ) :
    0 ≤ ∑ i, (y i - avg y)^2 :=
  Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- 损失为零 ⇔ 投影是恒等（已在不动点上）。有损恰好发生在非不动点。 -/
theorem variance_loss_eq_zero_iff {n : ℕ} (_hn : n ≠ 0) (y : Fin n → ℚ) :
    ∑ i, (y i - avg y)^2 = 0 ↔ meanProj y = y := by
  constructor
  · intro h
    have hnonneg : ∀ i ∈ Finset.univ, 0 ≤ (y i - avg y)^2 := fun i _ => sq_nonneg _
    have hall := (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp h
    funext i
    have hi : (y i - avg y)^2 = 0 := hall i (Finset.mem_univ i)
    have hz : y i - avg y = 0 := sq_eq_zero_iff.mp hi
    show avg y = y i
    linarith
  · intro h
    apply Finset.sum_eq_zero
    intro i _
    have hi : avg y = y i := congrFun h i
    rw [hi]
    ring

/-- 投影有损：n=2 时平均值相同但向量不同。 -/
theorem meanProj_not_injective : ¬ Function.Injective (meanProj (n := 2)) := by
  intro hinj
  have hv : meanProj (n := 2) ![1, 3] = meanProj (n := 2) ![2, 2] := by
    funext i; fin_cases i <;> norm_num [meanProj, avg, Fin.sum_univ_two]
  have hne : (![1, 3] : Fin 2 → ℚ) ≠ ![2, 2] := by
    intro h; have := congrFun h 0; norm_num at this
  exact hne (hinj hv)

/-- 有损的推论：平均投影没有左逆（不存在 g 使 g ∘ π = id）。 -/
theorem meanProj_no_leftInverse :
    ¬ ∃ g : (Fin 2 → ℚ) → (Fin 2 → ℚ), ∀ y, g (meanProj y) = y :=
  not_leftInverse_of_not_injective _ meanProj_not_injective

/-- 作为 ℚ-线性映射的平均投影。 -/
noncomputable def meanLin (n : ℕ) : (Fin n → ℚ) →ₗ[ℚ] (Fin n → ℚ) where
  toFun := meanProj
  map_add' := by
    intro x y
    funext i
    simp only [meanProj, Pi.add_apply, avg, Finset.sum_add_distrib, add_div]
  map_smul' := by
    intro a x
    funext i
    simp only [meanProj, Pi.smul_apply, smul_eq_mul, avg, ← Finset.mul_sum, RingHom.id_apply]
    ring

/-- `LinearMap.IsProj`：平均投影是到其像（常值向量子空间）上的投影。 -/
theorem meanLin_isProj (n : ℕ) (hn : n ≠ 0) :
    LinearMap.IsProj (LinearMap.range (meanLin n)) (meanLin n) where
  map_mem x := LinearMap.mem_range_self _ _
  map_id x hx := by
    obtain ⟨y, rfl⟩ := hx
    simpa [meanLin] using meanProj_idem hn y

theorem meanLin_isIdempotent (n : ℕ) (hn : n ≠ 0) : IsIdempotentElem (meanLin n) :=
  (meanLin_isProj n hn).isIdempotentElem

end MeanProjection

/-! ## 五、投影损失落区间：E_n = θ0 / 2^(n+1)，减半、嵌套、夹逼唯一 -/

section IntervalLoss

/-- 第 n 层损失半径 E_n = θ0 / 2^(n+1)（ℚ 上定义，非浮点）。 -/
noncomputable def E (θ0 : ℚ) (n : ℕ) : ℚ := θ0 / (2 : ℚ)^(n + 1)

/-- E_{n+1} = E_n / 2：每投影一次损失半径减半。 -/
theorem E_succ (θ0 : ℚ) (n : ℕ) : E θ0 (n + 1) = E θ0 n / 2 := by
  unfold E
  rw [pow_succ]
  ring

theorem E_pos (θ0 : ℚ) (hθ : 0 < θ0) (n : ℕ) : 0 < E θ0 n := by
  unfold E
  positivity

theorem E_antitone (θ0 : ℚ) (hθ : 0 ≤ θ0) : Antitone (E θ0) := by
  intro m n hmn
  unfold E
  apply div_le_div_of_nonneg_left hθ (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (by omega)

/-- E_n → 0（∀ε>0 ∃n, E_n<ε）：用 Mathlib 的 `exists_pow_lt_of_lt_one`。 -/
theorem E_lt_of_pos (θ0 : ℚ) (hθ : 0 < θ0) {ε : ℚ} (hε : 0 < ε) :
    ∃ n : ℕ, E θ0 n < ε := by
  have hb : (0 : ℚ) < 2 * ε / θ0 := by positivity
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (y := (1/2 : ℚ)) hb (by norm_num)
  refine ⟨n, ?_⟩
  have hE : E θ0 n = θ0 * ((1/2 : ℚ))^(n+1) := by
    unfold E
    rw [one_div_pow]
    field_simp
  rw [hE, pow_succ]
  have h1 : θ0 * ((1/2 : ℚ)^n * (1/2)) < θ0 * ((2 * ε / θ0) * (1/2)) := by
    apply mul_lt_mul_of_pos_left _ hθ
    exact mul_lt_mul_of_pos_right hn (by norm_num)
  have h2 : θ0 * ((2 * ε / θ0) * (1/2)) = ε := by
    field_simp
  linarith

/-- 第 n 层区间（参照物读数的夹逼区间）[c − E_n, c + E_n]。 -/
noncomputable def cell (c θ0 : ℚ) (n : ℕ) : Set ℚ := Set.Icc (c - E θ0 n) (c + E θ0 n)

theorem cell_succ_subset (c θ0 : ℚ) (hθ : 0 ≤ θ0) (n : ℕ) :
    cell c θ0 (n+1) ⊆ cell c θ0 n := by
  intro x hx
  simp only [cell, Set.mem_Icc] at hx ⊢
  have hE : E θ0 (n+1) = E θ0 n / 2 := E_succ θ0 n
  have hpos : 0 ≤ E θ0 n := by unfold E; positivity
  constructor <;> linarith [hx.1, hx.2]

theorem cell_antitone (c θ0 : ℚ) (hθ : 0 ≤ θ0) : Antitone (cell c θ0) := by
  intro m n hmn
  induction hmn with
  | refl => exact le_refl _
  | @step k _ ih => exact Set.Subset.trans (cell_succ_subset c θ0 hθ k) ih

/-- 夹逼唯一：若 x 落在所有层区间里，则 x = c（真值只能是极限点）。 -/
theorem mem_cell_all_iff (c θ0 : ℚ) (hθ : 0 < θ0) (x : ℚ) :
    (∀ n, x ∈ cell c θ0 n) ↔ x = c := by
  constructor
  · intro hx
    by_contra hne
    have hpos : 0 < |x - c| := abs_pos.mpr (sub_ne_zero.mpr hne)
    obtain ⟨n, hn⟩ := E_lt_of_pos θ0 hθ hpos
    have hxn := hx n
    simp only [cell, Set.mem_Icc] at hxn
    have habs : |x - c| ≤ E θ0 n := by
      rw [abs_le]
      constructor <;> linarith [hxn.1, hxn.2]
    linarith
  · intro h
    subst h
    intro n
    simp only [cell, Set.mem_Icc]
    have hE := E_pos θ0 hθ n
    constructor <;> linarith

/-- 区间宽度：2E_n = θ0 / 2^n。 -/
theorem cell_width (c θ0 : ℚ) (n : ℕ) :
    (c + E θ0 n) - (c - E θ0 n) = θ0 / (2 : ℚ)^n := by
  unfold E
  have h2 : (2 : ℚ)^(n+1) = (2:ℚ)^n * 2 := by rw [pow_succ]
  rw [h2]
  field_simp
  ring

end IntervalLoss

end YuanYuUnified