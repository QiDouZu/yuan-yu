/-
┌─ 来源（阿余口径）──────────────
│ Stokes 离散闭链（DEC 侧面，口径台账第 23 条）
├─ 人话（证什么）────────────────
│ 证闭链 Σδf=0（telescoping 内核），任意顶点任意长度。
├─ 参考文献────────────────────
│ 自造 walkSum 定义，omega（应接 Finset.sum_range_sub 升级，见人读版 G5）
├─ 状态────────────────────────
│ 银级·待升级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
-- D2_Stokes.lean
-- D2 离散 Stokes 的一般形式（任意顶点类型 α，任意长度闭路/闭 1-链）。
-- 口径：δf(u→v)=f(v)−f(u)；闭链上 δf 的和 = 0（闭链 Σδf=0 的任意 n 形式）。
-- 不 import Mathlib；只用 Lean 4.36.0 核心。

namespace D2Stokes

variable {α : Type}

/-- 任意 m 步路径上 δf 的和（顶点序列 v : Nat → α，取前 m+1 个点）。 -/
def walkSum (f : α → Int) (v : Nat → α) : Nat → Int
  | 0 => 0
  | m + 1 => walkSum f v m + (f (v (m + 1)) - f (v m))

/-- 路径求和 = 端点差（任意长度 m）。 -/
theorem walkSum_eq (f : α → Int) (v : Nat → α) : ∀ m : Nat,
    walkSum f v m = f (v m) - f (v 0)
  | 0 => by simp [walkSum]
  | m + 1 => by
      rw [walkSum, walkSum_eq f v m]
      omega

/-- 闭路 Stokes：v 走 m 步回到起点（v m = v 0），则 Σδf = 0。 -/
theorem closed_walk_stokes (f : α → Int) (v : Nat → α) (m : Nat) (hv : v m = v 0) :
    walkSum f v m = 0 := by
  rw [walkSum_eq, hv]
  omega

/-- 有边界的 Stokes：不回起点时，Σδf = f(终点) − f(起点)。 -/
theorem walk_stokes (f : α → Int) (v : Nat → α) (m : Nat) :
    walkSum f v m = f (v m) - f (v 0) := walkSum_eq f v m

/-- 1-链：有向边 e=(u,v) 上 1-form w 的和。 -/
def edgeSum (w : α × α → Int) : List (α × α) → Int
  | [] => 0
  | e :: es => w e + edgeSum w es

/-- δf 作为 1-form：在边 (u,v) 上取值 f(v)−f(u)。 -/
def delta (f : α → Int) (e : α × α) : Int := f e.2 - f e.1

/-- 闭 1-链：终点多重集 = 起点多重集（每个点入次数=出次数）。 -/
def Closed (es : List (α × α)) : Prop :=
  (es.map (fun e => e.2)).Perm (es.map (fun e => e.1))

/-- Perm 不变性：映射后的 Int 和相同。 -/
theorem sum_map_eq_of_perm (f : α → Int) : ∀ {l₁ l₂ : List α}, l₁.Perm l₂ →
    (l₁.map f).sum = (l₂.map f).sum
  | _, _, List.Perm.nil => rfl
  | _, _, List.Perm.cons x p => by
      simp [List.map, List.sum_cons, sum_map_eq_of_perm f p]
  | _, _, List.Perm.swap x y l => by
      simp [List.map, List.sum_cons]
      omega
  | _, _, List.Perm.trans p q => by
      rw [sum_map_eq_of_perm f p, sum_map_eq_of_perm f q]

/-- 关键恒等式：Σ_{e∈es} δf(e) = Σ_head f − Σ_tail f。 -/
theorem edgeSum_delta_eq (f : α → Int) : ∀ es : List (α × α),
    edgeSum (fun e => delta f e) es
      = (es.map (fun e => f e.2)).sum - (es.map (fun e => f e.1)).sum
  | [] => by simp [edgeSum]
  | e :: es => by
      rw [edgeSum]
      rw [edgeSum_delta_eq f es]
      simp only [delta, List.map, List.sum_cons]
      omega

/-- D2 主定理：任意闭 1-链（任意顶点类型、任意条边）上 Σδf = 0。 -/
theorem closed_chain_stokes (f : α → Int) (es : List (α × α)) (h : Closed es) :
    edgeSum (fun e => delta f e) es = 0 := by
  rw [edgeSum_delta_eq f es]
  have hp := sum_map_eq_of_perm f h
  simp only [List.map_map, Function.comp_def] at hp
  omega

/-- 显式 Fin n / ℤ 版本：顶点 Fin n，闭链 Σδf=0。 -/
theorem closed_chain_stokes_fin (n : Nat) (f : Fin n → Int) (es : List (Fin n × Fin n))
    (h : Closed es) : edgeSum (fun e => delta f e) es = 0 :=
  closed_chain_stokes f es h

end D2Stokes
