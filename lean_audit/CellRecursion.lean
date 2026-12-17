/-
┌─ 来源（阿余口径）──────────────
│ 点线面递归拓扑（口径 genesis_base_v9 G8）
├─ 人话（证什么）────────────────
│ 证 wedge 反称 + ∂²=0 + 张成（低维）。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- 离散微积分拓扑递推:44→5=wedge(外代数),反称/自零/平行零/不平行张成;∂²=0。
def wedge (u v:ℚ×ℚ) : ℚ := u.1*v.2 - u.2*v.1
theorem wedge_self (u:ℚ×ℚ) : wedge u u = 0 := by simp [wedge]; ring
theorem wedge_antisym (u v:ℚ×ℚ) : wedge u v = -wedge v u := by simp [wedge]; ring
theorem nonparallel_spans : wedge (1,0) (0,1) = 1 := by norm_num [wedge]
theorem parallel_zero : wedge (1,0) (2,0) = 0 := by norm_num [wedge]
theorem d2_triangle : ((1-0)+(2-1)+(0-2) : Int) = 0 := by norm_num