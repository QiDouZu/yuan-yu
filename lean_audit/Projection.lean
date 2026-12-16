import Mathlib
-- 投影切分 π/collapse 与 顺切 L/lift：π∘L=id、L∘π≠id(有损)、π∘L∘π=π(幂等)。区别于维度切分∂(∂²=0)。
def lift (x:ℚ) (m:ℕ) : List ℚ := List.replicate m (x / m)
def collapse (v:List ℚ) : ℚ := v.sum
theorem pi_L (x:ℚ) (m:ℕ) (hm:m≠0) : collapse (lift x m) = x := by
  simp [collapse, lift, List.sum_replicate, hm]; field_simp
theorem pi_L_pi (y:List ℚ) (m:ℕ) (hm:m≠0) : collapse (lift (collapse y) m) = collapse y := pi_L _ _ hm
theorem L_pi_ne : lift (collapse [1/2,1/4]) 2 ≠ [1/2,1/4] := by
  norm_num [lift, collapse]