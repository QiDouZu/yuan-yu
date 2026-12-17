/-
┌─ 来源（阿余口径）──────────────
│ 投影保绝对（口径 axes_reference）
├─ 人话（证什么）────────────────
│ 证投影保绝对总量、幂等。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- 链接性质: 有限帧投影P保参照物不变量(总和), 只丢相对细节; 幂等。统一296/298/286。
def P (y:List ℚ) (m:ℕ) : List ℚ := List.replicate m (y.sum / m)
theorem proj_sum (y:List ℚ)(m:ℕ)(hm:m≠0) : (P y m).sum = y.sum := by
  simp [P, List.sum_replicate]; field_simp
theorem proj_idem (y:List ℚ)(m:ℕ)(hm:m≠0) : P (P y m) m = P y m := by
  simp [P, proj_sum, hm]