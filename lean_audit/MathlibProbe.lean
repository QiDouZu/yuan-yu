import Mathlib
example (x y : ℚ) : (x+y)^2 = x^2 + 2*x*y + y^2 := by ring
example : (2*(1/2:ℚ)/(1+(1/2:ℚ)*(1/2:ℚ))) = 4/5 := by norm_num
