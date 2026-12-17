/-
元语 v2 · 重新推理版（V2_ReDerivation.lean）

这份文件只做一件事：把 v2 手稿里“切分=沿一个被选定的方向取读数”的最小人话推导，
落成 Lean 可以检查的形式。它不声称任何统一物理，也不引用已撤回的铜级文件。

理论推导（人读）——
  设读数 P(p) = (p1+p2)/2，相对差 D(p) = p2-p1。
  任何 p 都能被 (P(p), D(p)) 唯一确定：p1 = P - D/2, p2 = P + D/2。
  所以“只看读数”丢的是 D；“把 D 也带上”就无损。这不是新物理，只是二维线性代数。
  n 次等分标度：E_n = θ0 / 2^(n+1)，则 E_{n+1} = E_n / 2。

Lean 落地：以下全部 exit 0 才算数。
-/
import Mathlib

namespace YuanYuV2

/-- 读数：两个分量的算术平均。 -/
def P (p : ℚ × ℚ) : ℚ := (p.1 + p.2) / 2

/-- 相对差：第二个分量减第一个。 -/
def D (p : ℚ × ℚ) : ℚ := p.2 - p.1

/-- 重建：由读数与相对差还原一对数。 -/
def L (a d : ℚ) : ℚ × ℚ := (a - d / 2, a + d / 2)

theorem P_L (a d : ℚ) : P (L a d) = a := by
  unfold P L; ring

theorem D_L (a d : ℚ) : D (L a d) = d := by
  unfold D L; ring

theorem L_PD (p : ℚ × ℚ) : L (P p) (D p) = p := by
  ext <;> simp [L, P, D] <;> ring

theorem P_not_injective : P (1, 3) = P (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2) := by
  constructor <;> norm_num [P]

/-- 反例：只凭读数不能恢复原对。 -/
theorem P_cannot_recover : ¬ ∃ f : ℚ → ℚ × ℚ, ∀ p, f (P p) = p := by
  rintro ⟨f, hf⟩
  have h1 := hf (1, 3)
  have h2 := hf (2, 2)
  have hp : P (1, 3) = P (2, 2) := by norm_num [P]
  have heq : ((1, 3) : ℚ × ℚ) = (2, 2) := by
    calc (1, 3) = f (P (1, 3)) := h1.symm
      _ = f (P (2, 2)) := by rw [hp]
      _ = (2, 2) := h2
  norm_num at heq

/-- 等分 m 份的列表。 -/
def diag (m : ℕ) (x : ℚ) : List ℚ := List.replicate m (x / m)

theorem sum_diag (x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x := by
  simp [diag, List.sum_replicate]
  field_simp

/-- π∘L=id：先把读数 x 等分到 m 个轴、再求和，回到 x。 -/
theorem cut_lossless (x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x := sum_diag x m hm

/-- 误差序列 E_n = θ0 / 2^(n+1)：每切一次减半。 -/
def E (θ0 : ℚ) (n : ℕ) : ℚ := θ0 / (2 : ℚ) ^ (n + 1)

theorem E_succ (θ0 : ℚ) (n : ℕ) : E θ0 (n + 1) = E θ0 n / 2 := by
  unfold E
  rw [pow_succ]
  ring

theorem E_diff (θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n + 1) = E θ0 (n + 1) := by
  rw [E_succ]; ring

end YuanYuV2