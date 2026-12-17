/-
┌─ 来源（阿余口径）──────────────
│ Stokes 加性（DEC 侧面，口径台账第 54 条格林定理）
├─ 人话（证什么）────────────────
│ 证 Stokes 任意 n 边形扇形加性（归纳）。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- D10_StokesAdditivity.lean
-- D10 Stokes 加性（任意剖分）：
--   (1) 任意 1-cochain w（反对称边权）绕四边形环流 = 两三角形环流之和（对角线抵消）；
--   (2) 任意 n 边形从顶点 a 扇形三角剖分：circ = Σ 三角形 circ（任意剖分归纳）；
--   (3) 精确形式 w=δf 沿任意闭路环流为 0（与 D2 一致）。
-- 不 import Mathlib；只用 Lean 4.36.0 核心。

namespace D10Stokes

variable {α : Type}

/-- 从 prev 出发沿列表走、最后回到 first 的环流；w 为任意有向边权。 -/
def loop (w : α → α → Int) (first prev : α) : List α → Int
  | [] => w prev first
  | b :: rest => w prev b + loop w first b rest

/-- 顶点列表 a :: rest 的闭合环流（a 出发，依次走过 rest，最后回到 a）。 -/
def circ (w : α → α → Int) : List α → Int
  | [] => 0
  | a :: rest => loop w a a rest

/-- D10 主定理（四边形加对角线 = 两三角形之和）：任意 α，任意反对称 w。 -/
theorem square_additivity (w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b)
    (a b c d : α) :
    circ w [a, b, c, d] = circ w [a, b, d] + circ w [b, c, d] := by
  simp [circ, loop]
  have h := hanti b d
  omega

/-- 另一条对角线（a-c）：四边形 = 三角形(a,b,c)+三角形(a,c,d)。 -/
theorem square_additivity_ac (w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b)
    (a b c d : α) :
    circ w [a, b, c, d] = circ w [a, b, c] + circ w [a, c, d] := by
  simp [circ, loop]
  have h := hanti a c
  omega

/-- 扇形三角剖分：fan a vs 把多边形 (a :: vs) 拆成依次的三角形 (a, v_i, v_{i+1}) 之和。 -/
def fan (w : α → α → Int) (a : α) : List α → Int
  | [] => 0
  | [_] => 0
  | b :: c :: rest => circ w [a, b, c] + fan w a (c :: rest)

/-- D10 一般剖分定理：任意 n 边形沿顶点 a 扇形剖分成 n−2 个三角形，环流相等。 -/
theorem fan_triangulation (w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b)
    (a : α) : ∀ vs : List α, circ w (a :: vs) = fan w a vs
  | [] => by
      simp [circ, loop, fan]
      have h := hanti a a
      omega
  | [b] => by
      simp [circ, loop, fan]
      have h := hanti a b
      omega
  | b :: c :: rest => by
      have ih := fan_triangulation w hanti a (c :: rest)
      simp only [fan]
      rw [← ih]
      simp [circ, loop]
      have h := hanti a c
      omega

/-- 精确形式（梯度场）沿任意列表的环流为 0：loop(δf)=f(first)−f(prev) 的直接推论。 -/
theorem loop_delta (f : α → Int) (first prev : α) : ∀ rest : List α,
    loop (fun u v => f v - f u) first prev rest = f first - f prev
  | [] => by simp [loop]
  | b :: rest => by
      simp [loop, loop_delta f first b rest]
      omega

/-- 任意闭路（任意顶点列表）上精确 1-form 的环流为 0。 -/
theorem circ_delta_zero (f : α → Int) : ∀ l : List α,
    circ (fun u v => f v - f u) l = 0
  | [] => rfl
  | a :: rest => by
      simp [circ, loop_delta f a a rest]

end D10Stokes
