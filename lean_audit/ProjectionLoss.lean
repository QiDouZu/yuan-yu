import Mathlib
-- 有损投影切刻度:勾股(正交)、损失sum0、幂等。norm_num。
theorem pythagoras : (1/2:ℚ)^2+(1/4)^2 = (3/8)^2+(3/8)^2 + (1/8)^2+(-1/8)^2 := by norm_num
theorem loss_sum : (1/8:ℚ)+(-1/8)=0 := by norm_num
theorem idem : let m:=((1/2:ℚ)+(1/4))/2; [m,m] = [((m+m)/2),((m+m)/2)] := by norm_num