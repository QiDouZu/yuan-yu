/-
┌─ 来源（阿余口径）──────────────
│ δ=∂* 伴随（DEC 侧面，口径 distinction_standard_v4 L0_dec）
├─ 人话（证什么）────────────────
│ 证边界算子 ∂ 与余边界 δ 的伴随关系 <∂e,f>=δf(e)，0/1 维特例。
├─ 参考文献────────────────────
│ 自造 Int 定义，Lean 核心 simp/omega（未接 Mathlib 内积伴随）
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- Adjoint.lean : ∂(反切) 与 δ(正切) 的伴随 = 真证明（非rfl）。Core。只量逻辑。
def boundary : Int → Int := fun x => if x = 1 then 1 else if x = 0 then -1 else 0
def cob (f : Int → Int) : Int := f 1 - f 0
def pairC0 (c f : Int → Int) : Int := c 0 * f 0 + c 1 * f 1
theorem adjoint (f : Int → Int) : pairC0 boundary f = cob f := by
  simp [boundary, pairC0, cob]; omega
theorem pair_add (c f g : Int → Int) : pairC0 c (fun x => f x + g x) = pairC0 c f + pairC0 c g := by
  simp only [pairC0]; rw [Int.mul_add, Int.mul_add]; omega
theorem pair_neg (c f : Int → Int) : pairC0 c (fun x => -f x) = -pairC0 c f := by
  simp only [pairC0]; rw [Int.mul_neg, Int.mul_neg]; omega