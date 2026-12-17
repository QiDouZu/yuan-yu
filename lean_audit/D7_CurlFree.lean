/-
┌─ 来源（阿余口径）──────────────
│ δ²=0 一般式（DEC 侧面）
├─ 人话（证什么）────────────────
│ 证 curl∘delta=0 任意三角形 + 恰当即无旋。
├─ 参考文献────────────────────
│ 自造定义，Lean 核心
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- D7_CurlFree.lean
-- D7 δ²=0（curl-free）：δ 的 δ 为零的一般形式。
-- 口径：δf(u,v)=f(v)−f(u)；curl w (a,b,c)=w(a,b)+w(b,c)+w(c,a)。
-- 任意顶点类型 α（Fin n 为特例），任意三角形：curl (δf) = 0。
-- 不 import Mathlib；只用 Lean 4.36.0 核心。

namespace D7CurlFree

variable {α : Type}

/-- 0-cochain f 的离散外微分（梯度）：δf(u,v)=f(v)−f(u)。 -/
def delta (f : α → Int) (u v : α) : Int := f v - f u

/-- 1-cochain w 的旋度（绕三角形 a→b→c→a 的环流）。 -/
def curl (w : α → α → Int) (a b c : α) : Int := w a b + w b c + w c a

/-- D7 主定理（curl-free）：任意 α、任意三角形，curl(δf)=0。即 δ∘δ=0。 -/
theorem curl_delta_zero (f : α → Int) (a b c : α) :
    curl (fun u v => delta f u v) a b c = 0 := by
  simp [curl, delta]
  omega

/-- 等价写法（用反对称边读法）：δf(a,b)+δf(b,c)−δf(a,c)=0。 -/
theorem curl_triangle_alt (f : α → Int) (a b c : α) :
    delta f a b + delta f b c - delta f a c = 0 := by
  simp [delta]; omega

/-- 退化三角形（两点）curl=0：w(a,b)+w(b,a) 的 δf 情形。 -/
theorem curl_degenerate_delta (f : α → Int) (a b : α) :
    delta f a b + delta f b a = 0 := by
  simp [delta]; omega

/-- 显式 ℤ / Fin n 版本：n 个顶点的任意三角形上 curl(δf)=0。 -/
theorem curl_delta_zero_fin (n : Nat) (f : Fin n → Int) (a b c : Fin n) :
    curl (fun u v => delta f u v) a b c = 0 := curl_delta_zero f a b c

/-- 旋度对 1-cochain 加法线性：curl(w₁+w₂)=curl w₁+curl w₂。 -/
theorem curl_add (w₁ w₂ : α → α → Int) (a b c : α) :
    curl (fun u v => w₁ u v + w₂ u v) a b c = curl w₁ a b c + curl w₂ a b c := by
  simp [curl]; omega

/-- 旋度对取负线性：curl(−w)=−curl w。 -/
theorem curl_neg (w : α → α → Int) (a b c : α) :
    curl (fun u v => - w u v) a b c = - curl w a b c := by
  simp [curl]; omega

/-- 任意闭 4-边形上 δf 的环流为 0（δ²=0 的另一可直接读法）。 -/
theorem square_delta_zero (f : α → Int) (a b c d : α) :
    delta f a b + delta f b c + delta f c d + delta f d a = 0 := by
  simp [delta]; omega

/-- 旋度作为 2-cochain 再取 δ? 这里给出三参数循环形式：curl(δf) 恒零。
    δ²=0 的口径即：exact 1-form 全为 curl-free。 -/
theorem exact_is_curl_free (f : α → Int) :
    ∀ a b c : α, curl (fun u v => delta f u v) a b c = 0 := fun a b c =>
  curl_delta_zero f a b c

end D7CurlFree
