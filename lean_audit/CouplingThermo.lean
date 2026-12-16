import Mathlib
theorem prob_sum (x:ℚ)(h:1+x≠0) : 1/(1+x)+x/(1+x)=1 := by field_simp
theorem detailed_balance (x:ℚ)(_h:1+x≠0) : x/(1+x)=x*(1/(1+x)) := by ring
theorem m_two (x:ℚ)(h:1+x≠0) : 1/(1+x)-x/(1+x)=(1-x)/(1+x) := by field_simp <;> try ring
theorem varC (x:ℚ)(h:1+x≠0) : let p0:=1/(1+x); let p1:=x/(1+x); p1*(1-p1)^2+p0*p1^2 = x/(1+x)^2 := by
  dsimp only; field_simp <;> try ring