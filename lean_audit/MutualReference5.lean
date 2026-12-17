/-
┌─ 来源（阿余口径）──────────────────────────────
│ 阿余口径：坍缩=丢失=纠缠熵（坍缩_丢失_无穷逼近_20261218）
├─ 人话（这个文件证什么）────────────────────────
│ 证明：Bell 最大纠缠态的纠缠熵 = ln 2（只看一半丢 1 bit）。这是「未见到=丢失」的定量内核。
├─ 参考文献───────────────────────────────────
│ Mathlib：Real.log_div / Real.log_one（对数运算）；物理：von Neumann 熵 S=−Tr(ρ ln ρ)
└─ 状态：Lean 4.36.0 编译 exit 0 已验证
-/
import Mathlib

/- 互指 8：纠缠熵 = ln 2（Bell 最大纠缠态的最小可算内核）
   Bell 态 |ψ⟩ = (|00⟩+|11⟩)/√2，约化密度矩阵 ρ_A = diag(1/2, 1/2)。
   纠缠熵 S_A = -(1/2 ln(1/2) + 1/2 ln(1/2)) = ln 2。
   这就是「两半最大纠缠，只看一半丢 1 bit」的数学。
   注：Landauer 原理（擦 1 bit 花 kT·ln2 能量）是这条的物理承接，但不写成 rfl 重言式，
   只在这里记一句：信息熵 ln2 ⟷ 能量 k_B T ln2，比例由温度 T 定。-/

namespace MutualReference5

open Real

/-- 纠缠熵 = ln 2：Bell 态约化密度矩阵的两个本征值都是 1/2，
    熵 = -(1/2·ln(1/2) + 1/2·ln(1/2)) = ln 2。接 Mathlib 的 log_div。-/
theorem bell_entanglement_entropy_eq_ln_two :
    -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2)) = Real.log 2 := by
  have hlog : Real.log (1 / 2 : ℝ) = - Real.log 2 := by
    rw [Real.log_div (by norm_num : (1 : ℝ) ≠ 0) (by norm_num : (2 : ℝ) ≠ 0)]
    rw [Real.log_one]
    ring
  rw [hlog]
  ring

end MutualReference5
