/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 13 条「SU(2)≅单位四元数」+ 第 11 条 Born ‖z‖²=1
├─ 人话（证什么）────────────────
│ 单位四元数（范数 1）乘法封闭 = SU(2) 群封闭 = Born 保范的群论版本
├─ 参考文献────────────────────
│ Mathlib：Quaternion.normSq（乘法同态）/ Quaternion.normSq_star / map_pow
└─ 状态：exit 0
-/
import Mathlib

/- 互指 15：SU(2) ≅ 单位四元数（Born 保范的群论版本）
   阿余口径：完整理论清单第 13 条「SU(2)≅单位四元数」，第 11 条 Born ‖z‖²=1。
   证：单位四元数（范数 1）在乘法下封闭——这是 SU(2) 群的核心性质。
   接 Quaternion.normSq 是乘法同态（MutualReference 已证 born_norm_mul）。-/

namespace MutualReference12

/-- 单位四元数乘法封闭：范数都是 1 的两个四元数，乘积范数还是 1。
    这就是 SU(2) 群封闭性 = Born 保范 ‖z‖²=1 的群论版本。-/
theorem unit_quaternion_closed (a b : Quaternion ℚ)
    (ha : Quaternion.normSq a = 1) (hb : Quaternion.normSq b = 1) :
    Quaternion.normSq (a * b) = 1 := by
  rw [map_mul Quaternion.normSq a b]
  rw [ha, hb]
  norm_num

/-- 单位四元数的共轭：范数 1 的四元数，其共轭（star）范数也 1。-/
theorem unit_quaternion_conj (a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) :
    Quaternion.normSq (star a) = 1 := by
  rw [Quaternion.normSq_star]
  exact ha

/-- 单位四元数对任意幂封闭（子群）。-/
theorem unit_quaternion_pow (a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) (n : ℕ) :
    Quaternion.normSq (a ^ n) = 1 := by
  rw [map_pow Quaternion.normSq a n]
  rw [ha]
  norm_num

end MutualReference12
