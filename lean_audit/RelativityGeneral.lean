/-
┌─ 来源（阿余口径）──────────────
│ 相对论一般恒等（口径台账第 8 条）
├─ 人话（证什么）────────────────
│ 证相对论一般恒等。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
import Mathlib
-- 一般相对论有理核 = 多项式恒等（ring，∀t，无除法侧条件）。除法形式见 Relativity.lean 具体刻度。
theorem rel_key (t:ℚ) : (1+t*t)^2 - 4*t*t = (1-t*t)^2 := by ring
theorem compose_half_num (t:ℚ) : (t+t)*(1+t*t) = 2*t*(1+t*t) := by ring
theorem half_cut_num (t:ℚ) : t*((1+t*t)+(1-t*t)) = 2*t := by ring