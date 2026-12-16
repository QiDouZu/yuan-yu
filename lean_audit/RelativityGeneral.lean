import Mathlib
-- 一般相对论有理核 = 多项式恒等（ring，∀t，无除法侧条件）。除法形式见 Relativity.lean 具体刻度。
theorem rel_key (t:ℚ) : (1+t*t)^2 - 4*t*t = (1-t*t)^2 := by ring
theorem compose_half_num (t:ℚ) : (t+t)*(1+t*t) = 2*t*(1+t*t) := by ring
theorem half_cut_num (t:ℚ) : t*((1+t*t)+(1-t*t)) = 2*t := by ring