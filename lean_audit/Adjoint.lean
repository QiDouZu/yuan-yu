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