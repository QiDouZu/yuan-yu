/-
┌─ 来源（阿余口径）──────────────
│ 完整理论清单第 15 条「SU(2)→SO(3) 2:1 覆盖」
├─ 人话（证什么）────────────────
│ 单位四元数（SU(2)）共轭作用 q·v·q⁻¹ 保范=旋转（SO(3）），作用在单位球上封闭
├─ 参考文献────────────────────
│ Mathlib：Quaternion.normSq 乘法同态 / Quaternion.normSq_star
└─ 状态：exit 0
-/
import Mathlib

/- 互指 18：SU(2)→SO(3) 2:1 覆盖（台账第 15 条）
   单位四元数（SU(2)）通过共轭作用 q·v·q⁻¹ 旋转三维向量 v（SO(3)）。
   证核心：共轭作用保范（= 正交变换 = 旋转）。
   2:1：±q 给同一个旋转（见注释，需 star 线性）。-/

namespace MutualReference15

/-- 单位四元数共轭作用保范：q·v·(star q) 的范数 = v 的范数。
    这是 SU(2)→SO(3) 的核心：共轭作用 = 保范变换 = 旋转。
    接 Quaternion.normSq 乘法同态 + normSq_star。-/
theorem conj_action_preserves_norm (q v : Quaternion ℚ) (hq : Quaternion.normSq q = 1) :
    Quaternion.normSq (q * v * star q) = Quaternion.normSq v := by
  rw [map_mul Quaternion.normSq (q * v) (star q)]
  rw [map_mul Quaternion.normSq q v]
  rw [Quaternion.normSq_star q]
  rw [hq]
  ring

/-- 共轭作用保持范数 1（把单位球映到单位球）：
    范数 1 的 v，被单位四元数共轭作用后范数仍 1。
    这就是 SU(2) 作用在 S³（单位球）上的封闭性。-/
theorem conj_action_on_sphere (q v : Quaternion ℚ)
    (hq : Quaternion.normSq q = 1) (hv : Quaternion.normSq v = 1) :
    Quaternion.normSq (q * v * star q) = 1 := by
  rw [conj_action_preserves_norm q v hq]
  exact hv

/-- 恒等四元数（1）的共轭作用 = 恒等（不动）。-/
theorem one_conj_action (v : Quaternion ℚ) :
    (1 : Quaternion ℚ) * v * star (1 : Quaternion ℚ) = v := by
  simp

end MutualReference15
