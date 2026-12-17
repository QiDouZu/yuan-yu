/-
BridgeLn2 · ln2 共同模型连接（事后验证）

理论推导（人读）——
假设背景：
 A1 经典侧：Bool×Bool 上的联合分布 joint，支撑在 {(true,true),(false,false)}，各概率 1/2（完全关联均匀对）。
 A2 边缘化：marginal b = joint(b,true)+joint(b,false)（对另一变量求和，2 元空间）。
 A3 熵泛函：H2 p q = −(p ln p + q ln q)（Shannon/von Neumann 在二点谱上的共同形式）。
 A4 量子侧外部输入（不在 Lean 内证明，标注来源）：Bell 态 |ψ⟩=(|00⟩+|11⟩)/√2 的约化密度矩阵 ρ_A=Tr_B|ψ⟩⟨ψ| 的本征值为 (1/2,1/2)。
    来源：Nielsen–Chuang 量子信息标准教材（Bell 态偏迹计算）；元语内锚点 MR5:12-17 注释、MR5:25 实数等式。
推导步骤：
 1. 由 A1/A2 直接计算 marginal true = marginal false = 1/2（边缘化求和，非命名）。
 2. H2(1/2,1/2) = −(½ln½+½ln½) = ln2（Real.log_div/log_one；与 MR5:25 同式）。
 3. 故边缘读数熵 marginal_entropy = ln2；量子约化熵 H2(λ₁,λ₂) 在 A4 下 = ln2。
    连接类型（SAME_ASSUMPTIONS_BRIDGE 四分）：第1类（同一熵泛函 H2 在共同对象 (1/2,1/2) 上的两种读数）+ 第3类（共享交集模型：均匀二点边缘/谱）。
 4. 边界计算：联合熵 joint_entropy = H2(1/2,1/2) = ln2（支撑两点各 1/2）；
    经典「对全局的信息损失」classical_info_loss = joint_entropy − marginal_entropy = ln2 − ln2 = 0。
    而 marginal_entropy = ln2 > 0（Real.log_pos）。故 classical_info_loss ≠ marginal_entropy。
得到什么：在均匀二点共同模型下，边缘读数熵 = 量子约化熵 = ln2 = 1bit；连接是熵泛函在共同谱对象上的相等，已被 Lean 验证。
得不到什么（本文件证明的边界）：
 - 「投影损失=纠缠熵」若把损失定义为经典对全局的信息损失，则在此模型损失=0≠ln2，等式不成立（loss_not_reading_entropy）。
 - 一般投影算子/密度矩阵/偏迹对象不在 Mathlib，本文件没有它们；A4 是外部输入，不是 Lean 定理。
 - 不声称一般「投影损失=纠缠熵」（U3 仍待证）；不声称无限级数极限（MR11 只有有限和）。
落地：以下 theorem 编译 exit 0 才算数。新文件，不在 lean_audit 279 台账内，整合待批。
-/
import Mathlib

namespace BridgeLn2

noncomputable def joint (x : Bool × Bool) : ℝ := if x.1 = x.2 then 1/2 else 0
noncomputable def marginal (b : Bool) : ℝ := joint (b, true) + joint (b, false)

theorem marginal_half (b : Bool) : marginal b = 1/2 := by
  cases b <;> norm_num [marginal, joint]

noncomputable def H2 (p q : ℝ) : ℝ := -(p * Real.log p + q * Real.log q)

theorem H2_half_ln2 : H2 (1/2) (1/2) = Real.log 2 := by
  have hlog : Real.log (1/2 : ℝ) = -Real.log 2 := by
    rw [Real.log_div (by norm_num : (1:ℝ) ≠ 0) (by norm_num : (2:ℝ) ≠ 0), Real.log_one]
    ring
  simp only [H2, hlog]
  ring

noncomputable def marginal_entropy : ℝ := H2 (marginal true) (marginal false)

theorem marginal_entropy_ln2 : marginal_entropy = Real.log 2 := by
  simp only [marginal_entropy, marginal_half]
  exact H2_half_ln2

theorem joint_support : joint (true,true) = 1/2 ∧ joint (false,false) = 1/2 ∧ joint (true,false) = 0 ∧ joint (false,true) = 0 := by
  norm_num [joint]

noncomputable def joint_entropy : ℝ := H2 (1/2) (1/2)

noncomputable def classical_info_loss : ℝ := joint_entropy - marginal_entropy

theorem classical_info_loss_zero : classical_info_loss = 0 := by
  simp only [classical_info_loss, joint_entropy, marginal_entropy_ln2, H2_half_ln2]
  ring

theorem ln2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)

/- 边界定理：经典对全局信息损失(0) ≠ 边缘读数熵(ln2)。
   「投影损失=纠缠熵」只有在损失:=读数熵 的定义选择下才在此模型成立。 -/
theorem loss_not_reading_entropy : classical_info_loss ≠ marginal_entropy := by
  rw [classical_info_loss_zero, marginal_entropy_ln2]
  exact ne_of_lt ln2_pos

/- 连接定理：给定外部输入 A4（ρ_A 本征值=1/2,1/2），量子约化熵与经典边缘读数熵是同一泛函在共同对象上的读数，且都=ln2。 -/
theorem bridge_reduced_reading (p₁ p₂ : ℝ) (h₁ : p₁ = 1/2) (h₂ : p₂ = 1/2) :
    H2 p₁ p₂ = marginal_entropy ∧ H2 p₁ p₂ = Real.log 2 := by
  subst h₁; subst h₂
  exact ⟨H2_half_ln2.trans marginal_entropy_ln2.symm, H2_half_ln2⟩

end BridgeLn2