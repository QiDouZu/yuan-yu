/-
元语 v3 · 中间环节的严格 Lean 内核（V3_IntermediateLinks.lean）

本文件只证明三件可严格形式化的事，用来把“无损轴切/正交投影”和“有损斜投影”的中间环节接上：
  1. 沿 (1,1) 方向的均值映射是正交投影：幂等、残差与像正交、勾股分解成立。
  2. 斜投影 Q(x,y)=(x+2y,0) 是幂等的投影，但残差与像不正交。
  3. 斜投影可以把欧氏范数平方从 1 放大到 4；所以“斜投影”不是保能量的无损分解。

理论推导（人读）——
  记标准点积 <u,v>=u1v1+u2v2，‖u‖²=<u,u>。
  对 P(x,y)=((x+y)/2,(x+y)/2)：
    P(P(x,y)) = P((x+y)/2,(x+y)/2) = ((x+y)/2,(x+y)/2)=P(x,y)。
    令 r=(x,y)−P(x,y)=((x−y)/2,(y−x)/2)，<r,P(x,y)> = ((x−y)/2)((x+y)/2)+((y−x)/2)((x+y)/2)=0。
    于是 ‖(x,y)‖² = ‖P(x,y)+r‖² = ‖P(x,y)‖² + ‖r‖²（交叉项为 2<r,P>=0）。
  对 Q(x,y)=(x+2y,0)：
    Q(Q(x,y)) = Q(x+2y,0) = (x+2y,0)=Q(x,y)，所以 Q 是幂等投影（到 x 轴，沿 (2,-1)? 核为 x+2y=0）。
    Q(0,1)=(2,0)，(0,1)−Q(0,1)=(−2,1)；<(−2,1),(2,0)>=-4≠0，故 Q 不是正交投影。
    ‖Q(0,1)‖²=4>1=‖(0,1)‖²；斜投影可以放大范数，不能把“投影”一律说成无损。

Lean 落地：以下全部 exit 0 才算数。
-/
import Mathlib

namespace YuanYuV3

/-- ℚ² 上的标准点积。 -/
def dot (x y : ℚ × ℚ) : ℚ := x.1 * y.1 + x.2 * y.2

/-- 欧氏范数平方。 -/
def norm2 (x : ℚ × ℚ) : ℚ := dot x x

/-- 沿 (1,1) 方向的均值（正交）投影。 -/
def diagProj (x : ℚ × ℚ) : ℚ × ℚ := ((x.1 + x.2) / 2, (x.1 + x.2) / 2)

theorem diagProj_idem (x : ℚ × ℚ) : diagProj (diagProj x) = diagProj x := by
  ext <;> simp [diagProj]

theorem diagProj_orthogonal (x : ℚ × ℚ) :
    dot (x - diagProj x) (diagProj x) = 0 := by
  simp [dot, diagProj]
  ring

theorem pythagoras_diag (x : ℚ × ℚ) :
    norm2 x = norm2 (diagProj x) + norm2 (x - diagProj x) := by
  simp [norm2, dot, diagProj]
  ring

/-- 到 x 轴的斜投影 Q(x,y)=(x+2y,0)：幂等，但非正交。 -/
def skewProj (x : ℚ × ℚ) : ℚ × ℚ := (x.1 + 2 * x.2, 0)

theorem skewProj_idem (x : ℚ × ℚ) : skewProj (skewProj x) = skewProj x := by
  ext <;> simp [skewProj]

theorem skewProj_not_orthogonal :
    dot (((0, 1) : ℚ × ℚ) - skewProj (0, 1)) (skewProj (0, 1)) ≠ 0 := by
  norm_num [dot, skewProj]

theorem skewProj_expands_norm2 :
    norm2 (skewProj (0, 1)) = 4 ∧ norm2 (((0, 1) : ℚ × ℚ)) = 1 := by
  constructor <;> norm_num [norm2, dot, skewProj]

/-- 幂等线性分解的加法定理（任意线性映射 P，P∘P=P 时 x=Px+(x−Px)）。 -/
theorem idem_add_decomp {V : Type*} [AddCommGroup V] (P : V → V) (x : V) :
    P x + (x - P x) = x := by
  abel

end YuanYuV3