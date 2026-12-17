/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：垂直切分无损 vs 非垂直投影有损（影子=一类错误）
├─ 人话（这个文件证什么）────────────────────────
│ 证明：正交投影是损失最小的投影（垂直切无损），任何非垂直逼近损失 ≥ 正交投影损失。
├─ 参考文献───────────────────────────────────
│ Mathlib：Submodule.starProjection_minimal（正交投影最小距离）
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib
import Mathlib.Analysis.InnerProductSpace.Projection.Basic

/- 互指 9：垂直切分无损 vs 非垂直投影有损（一类错误 = 影子）
   阿余洞察：1→2 是轴切分（垂直，无损）；2→4 是投影（非垂直，45° 影子，有损）。
   切分每次垂直切分，才能达到无穷（割圆术对半垂直切）。
   数学对应：正交投影是损失最小的投影（Mathlib starProjection_minimal）。
   定理：任何非垂直的「投影/逼近」损失 ≥ 垂直（正交）投影的损失。-/

namespace MutualReference6

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- 垂直切分（正交投影）无损：损失 = 到子空间的最小距离（下确界）。
    任何其他投影/逼近 x ∈ U 的损失都不小于正交投影的损失。
    即：垂直投影是损失最小的切分，非垂直投影只会更差（一类错误=影子）。-/
theorem orthogonal_cut_loss_minimal (U : Submodule ℝ E) [U.HasOrthogonalProjection]
    (y : E) (x : U) :
    ‖y - (U.starProjection y : E)‖ ≤ ‖y - (x : E)‖ := by
  rw [U.starProjection_minimal y]
  exact ciInf_le (⟨0, by rintro _ ⟨x, rfl⟩; exact norm_nonneg _⟩) x

/-- 推论：正交投影的损失永远非负，是「切分垂直、损失单调减到 0」的基础。-/
theorem orthogonal_cut_loss_ge_zero (U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E) :
    0 ≤ ‖y - (U.starProjection y : E)‖ := norm_nonneg _

end MutualReference6
