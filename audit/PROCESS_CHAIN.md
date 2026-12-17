# 过程证据链（Process Evidence Chain · v2）

> 每条 theorem：结论（Lean 陈述）→ 人读推导 → Lean 用了什么 → Mathlib/标准锚点。证据等级：人读段由审计者按原推导文档与 Lean 源码整理；Lean 形态为静态解析；编译为实测（见 COMPILE.md）。
> 重要纠偏：多数人读推导本身是标准数学/物理的有效推导；问题是 AI 复述把它升格成「新定理/统一理论」、把未接的桥（G1/G3/G7/G8）说成已证、部分 Lean 只写了弱化重述。v2 把推导嵌到正确锚点，撤回错误标签与未证胶水。

## 汇总（自动计数）

- 已对齐（自包含·初等）：24 条
- 已对齐（自包含）：109 条
- 作废（不计入 active 证据）：22 条
- 已对齐（人读推导→Lean→Mathlib）：45 条
- 已对齐（标准代数）：11 条
- 已对齐（标准分析）：4 条
- 已对齐（初等数论）：36 条
- 已对齐（引用 Mathlib）：2 条
- 部分对齐（rfl 重言式需修）：2 条
- 已对齐（v2 重推·定义展开）：9 条
- 已对齐（v3 中间环节·Lean 已证）：7 条
- 已对齐（v4 相对频率·Lean 已证）：8 条

## 逐文件过程链

### lean_audit/Adjoint.lean（银级，已对齐（自包含·初等），3 条 theorem）

**人读推导（本文件）：** 边界 ∂ 与余边界 δ 的 0/1 维特例：C0 链（0-链）的边界是系数求和；δf 在边 [u,v] 上的值=f(v)−f(u)。由定义展开，配对 ⟨∂e,f⟩ 与 ⟨e,δf⟩ 同式；加法/数乘来自求和的线性。

**Mathlib/标准锚点：** 自造 Int 定义；ring/omega；Mathlib 的连续线性伴随版本见 MutualReference2。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Adjoint::adjoint` | 15 | 机械闭合（omega+simp） | simp, omega | `(f : Int → Int) : pairC0 boundary f = cob f` |
| `Adjoint::pair_add` | 17 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(c f g : Int → Int) : pairC0 c (fun x => f x + g x) = pairC0 c f + pairC0 c g` |
| `Adjoint::pair_neg` | 19 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(c f : Int → Int) : pairC0 c (fun x => -f x) = -pairC0 c f` |

### lean_audit/AnchorFixed.lean（银级，已对齐（自包含），2 条 theorem）

**人读推导（本文件）：** 旋转保范特例；平移差 (a+c)−(a+c)=0。

**Mathlib/标准锚点：** nlinarith；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `AnchorFixed::anchor_norm_fixed` | 13 | 结构化推导（have） | rw, ring, have | `(a b c s:ℚ)(h:c*c+s*s=1)(hab:a*a+b*b=1) : (c*a-s*b)^2+(s*a+c*b)^2=1` |
| `AnchorFixed::anchor_diff_fixed` | 16 | 机械闭合（ring） | ring | `(a c:ℚ) : (a+c)-(a+c)=0` |

### lean_audit/AxesReference.lean（银级，已对齐（自包含），4 条 theorem）

**人读推导（本文件）：** 等分 lift 后求和=x；π∘L=id；π∘L∘π=π；损失和 1/8+(−1/8)=0；具体 2 样本勾股数例。

**Mathlib/标准锚点：** List.sum_replicate；field_simp；norm_num。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `AxesReference::proj_idempotent` | 19 | 机械闭合（field_simp+simp） | simp, field_simp | `(y : List ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift (collapse y) m) = collapse y` |
| `AxesReference::invariant_under_axes` | 25 | 机械闭合（field_simp+simp） | simp, field_simp | `(x : ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift x m) = x` |
| `AxesReference::loss_sum_zero` | 31 | 机械闭合（norm_num） | norm_num | `: (1/8 : ℚ) + (-1/8) = 0` |
| `AxesReference::pythagoras_split` | 34 | 机械闭合（norm_num） | norm_num | `: (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2` |

### lean_audit/Bottom.lean（银级，已对齐（自包含·初等），21 条 theorem）

**人读推导（本文件）：** δf(u,v)=f(v)−f(u)。线性/反称/自零/乘积法则由展开和 ring/omega；望远镜是中间项相消；平方非负与 Dirichlet 是 x²≥0 的相加。

**Mathlib/标准锚点：** unfold delta；ring；omega；Int.mul_nonneg。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Bottom::delta_const` | 13 | 机械闭合（simp） | simp | `(c u v : Int) : delta (fun _ => c) u v = 0` |
| `Bottom::delta_lin` | 16 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f g : Int → Int) (a b u v : Int) : delta (fun x => a * f x + b * g x) u v = a * delta f u v + b * delta g u v` |
| `Bottom::delta_neg` | 21 | 机械闭合（omega+simp） | simp, omega | `(f : Int → Int) (u v : Int) : delta (fun x => - f x) u v = - delta f u v` |
| `Bottom::delta_sub` | 24 | 机械闭合（omega+simp） | simp, omega | `(f g : Int → Int) (u v : Int) : delta (fun x => f x - g x) u v = delta f u v - delta g u v` |
| `Bottom::delta_telescope3` | 27 | 机械闭合（omega） | omega | `(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) = f 3 - f 0` |
| `Bottom::delta_zero_iff` | 30 | 机械闭合（omega+simp） | simp, omega | `(f : Int → Int) (u v : Int) : delta f u v = 0 ↔ f v = f u` |
| `Bottom::delta_add` | 34 | 机械闭合（omega+simp） | simp, omega | `(f g : Int → Int) (u v : Int) : delta (fun x => f x + g x) u v = delta f u v + delta g u v` |
| `Bottom::delta_antisym` | 37 | 机械闭合（omega+simp） | simp, omega | `(f : Int → Int) (u v : Int) : delta f u v = - delta f v u` |
| `Bottom::delta_telescope4` | 40 | 机械闭合（omega） | omega | `(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 4 - f 3) = f 4 - f 0` |
| `Bottom::delta_zero_self` | 43 | 机械闭合（simp） | simp | `(f : Int → Int) (u : Int) : delta f u u = 0` |
| `Bottom::delta_mul` | 46 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f g : Int → Int) (u v : Int) : delta (fun x => f x * g x) u v = g v * delta f u v + f u * delta g u v` |
| `Bottom::delta_cycle3_zero` | 53 | 机械闭合（omega） | omega | `(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 0 - f 2) = 0` |
| `Bottom::delta_cycle4_zero` | 56 | 机械闭合（omega） | omega | `(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3) = 0` |
| `Bottom::stokes_additivity` | 59 | 机械闭合（omega） | omega | `(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3) = ((f 1 - f 0) + (f 3 - f 1) + (f 0 - f 3)) + ((f 2 - f 1) + (f 3 - f 2) + (f 1 - f 3))` |
| `Bottom::int_sq_nonneg` | 64 | 结构化推导（have） | omega, grind, exact, have | `(x : Int) : 0 ≤ x * x` |
| `Bottom::dirichlet2_nonneg` | 71 | 结构化推导（have） | omega, have | `(a b : Int) : 0 ≤ a * a + b * b` |
| `Bottom::dirichlet4_nonneg` | 74 | 结构化推导（have） | omega, have | `(a b c d : Int) : 0 ≤ a * a + b * b + c * c + d * d` |
| `Bottom::dirichlet_delta2_nonneg` | 78 | 结构化推导（have） | omega, have | `(f : Int → Int) : 0 ≤ delta f 0 1 * delta f 0 1 + delta f 1 2 * delta f 1 2` |
| `Bottom::dirichlet_weighted2_nonneg` | 81 | 结构化推导（have） | omega, have | `(f : Int → Int) (c1 c2 : Int) (h1 : 0 ≤ c1) (h2 : 0 ≤ c2) : 0 ≤ c1 * (delta f 0 1 * delta f 0 1) + c2 * (delta f 1 2 * delta f 1 2)` |
| `Bottom::delta_const_add` | 87 | 机械闭合（omega+simp） | simp, omega | `(f : Int → Int) (c : Int) (u v : Int) : delta (fun x => f x + c) u v = delta f u v` |
| `Bottom::summation_by_parts2` | 90 | 重写/引用（rw+grind） | rw, grind | `(f0 f1 g0 g1 : Int) : f0 * (g1 - g0) = f1 * g1 - f0 * g0 - g1 * (f1 - f0)` |

### lean_audit/CellRecursion.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** ℚ² 上 wedge(u,v)=u1v2−u2v1：反称、自楔 0；非平行 (1,0),(0,1) wedge=1；平行 (1,0),(2,0) wedge=0；三角形边界和 (1−0)+(2−1)+(0−2)=0。

**Mathlib/标准锚点：** norm_num；ring；unfold wedge。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `CellRecursion::wedge_self` | 14 | 机械闭合（ring+simp） | simp, ring | `(u:ℚ×ℚ) : wedge u u = 0` |
| `CellRecursion::wedge_antisym` | 15 | 机械闭合（ring+simp） | simp, ring | `(u v:ℚ×ℚ) : wedge u v = -wedge v u` |
| `CellRecursion::nonparallel_spans` | 16 | 机械闭合（norm_num） | norm_num | `: wedge (1,0) (0,1) = 1` |
| `CellRecursion::parallel_zero` | 17 | 机械闭合（norm_num） | norm_num | `: wedge (1,0) (2,0) = 0` |
| `CellRecursion::d2_triangle` | 18 | 机械闭合（norm_num） | norm_num | `: ((1-0)+(2-1)+(0-2) : Int) = 0` |

### lean_audit/Coupling.lean（银级，已对齐（自包含），7 条 theorem）

**人读推导（本文件）：** 同 Projection；具体列表 [1/2,1/4] 均值=3/8，lift 后 [3/8,3/8]≠原；损失 [1/8,−1/8]，和零；相位差平移不变；锁相相位差恒定；差零⇔相等。

**Mathlib/标准锚点：** List.sum_replicate；field_simp；norm_num；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Coupling::coupling_pi_L` | 18 | 机械闭合（field_simp+simp） | simp, field_simp | `(x : ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift x m) = x` |
| `Coupling::projection_L_pi_ne` | 22 | 机械闭合（norm_num） | norm_num | `: lift (collapse [1/2, 1/4]) 2 ≠ [1/2, 1/4]` |
| `Coupling::projection_loss_orthogonal` | 26 | 机械闭合（norm_num） | norm_num | `: (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2` |
| `Coupling::projection_loss_sum_zero` | 29 | 机械闭合（norm_num） | norm_num | `: (1/8 : ℚ) + (-1/8) = 0` |
| `Coupling::relative_diff_shift_invariant` | 32 | 机械闭合（ring） | ring | `(a b g : ℚ) : (b + g) - (a + g) = b - a` |
| `Coupling::phase_lock_constant_diff` | 37 | 机械闭合（ring） | ring | `(θ₁ θ₂ ω t : ℚ) : (θ₂ + ω * t) - (θ₁ + ω * t) = θ₂ - θ₁` |
| `Coupling::relative_diff_zero_iff` | 42 | 机械闭合（constructor+intro+linarith） | linarith, constructor, intro | `(a b : ℚ) : b - a = 0 ↔ a = b` |

### lean_audit/CouplingLift.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** P(p)=(p1+p2)/2、D(p)=p2−p1、L(a,d)=(a−d/2,a+d/2)。P(L(a,d))=a、D(L(a,d))=d；L(P(p),D(p))=p。P(1,3)=P(2,2)=2 非单射。

**Mathlib/标准锚点：** ring；norm_num；ext。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `CouplingLift::proj_not_injective` | 20 | 机械闭合（constructor+norm_num） | norm_num, constructor | `: proj (1, 3) = proj (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2)` |
| `CouplingLift::couple_reconstructs` | 26 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(a b : ℚ) : lift (proj (a, b)) (rel (a, b)) = (a, b)` |
| `CouplingLift::couple_unique` | 31 | 重写/引用（ring_nf+unfold+constructor） | ring_nf, unfold, constructor | `(p d : ℚ) : proj (lift p d) = p ∧ rel (lift p d) = d` |

### lean_audit/CouplingLiftN.lean（银级，已对齐（自包含），2 条 theorem）

**人读推导（本文件）：** 三维均值 P3(a,b,c)=(a+b+c)/3，相对差取两个差；由均值+两个差解出三坐标。反例 (1,3,5) 与 (3,3,3) 同均值 3。

**Mathlib/标准锚点：** ring；norm_num；有序三元组展开。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `CouplingLiftN::couple_reconstructs_n3` | 21 | 机械闭合（ring_nf+simp） | simp, ring_nf | `(a b c : ℚ) : lift3 (proj3 (a, b, c)) (rel3 (a, b, c)).1 (rel3 (a, b, c)).2 = (a, b, c)` |
| `CouplingLiftN::proj_not_inj_n3` | 27 | 机械闭合（constructor+norm_num） | norm_num, constructor | `: proj3 (1, 3, 5) = proj3 (3, 3, 3) ∧ ((1, 3, 5) : ℚ × ℚ × ℚ) ≠ (3, 3, 3)` |

### lean_audit/CouplingThermo.lean（银级，已对齐（自包含），4 条 theorem）

**人读推导（本文件）：** 两态 toy：p0=1/(1+x)、p1=x/(1+x)。和为 1；p1/p0=x；m=p0−p1=(1−x)/(1+x)；方差 C 的代数式。

**Mathlib/标准锚点：** field_simp；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `CouplingThermo::prob_sum` | 12 | 机械闭合（field_simp） | field_simp | `(x:ℚ)(h:1+x≠0) : 1/(1+x)+x/(1+x)=1` |
| `CouplingThermo::detailed_balance` | 13 | 机械闭合（ring） | ring | `(x:ℚ)(_h:1+x≠0) : x/(1+x)=x*(1/(1+x))` |
| `CouplingThermo::m_two` | 14 | 机械闭合（field_simp+ring） | ring, field_simp | `(x:ℚ)(h:1+x≠0) : 1/(1+x)-x/(1+x)=(1-x)/(1+x)` |
| `CouplingThermo::varC` | 15 | 结构化推导（let） | ring, field_simp, let | `(x:ℚ)(h:1+x≠0) : let p0` |

### lean_audit/D10_StokesAdditivity.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** 反称权重 w(b,a)=−w(a,b)。四边形环流 circ[a,b,c,d] 拆成两三角形 [a,b,d]+[b,c,d] 时公共边反向抵消；扇形归纳对任意列表同理；闭路 delta 和为零（望远镜）。

**Mathlib/标准锚点：** List 递归 simp；omega；反称 hanti。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `D10_StokesAdditivity::square_additivity` | 33 | 结构化推导（have） | simp, omega, have | `(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a b c d : α) : circ w [a, b, c, d] = circ w [a, b, d] + circ w [b, c, d]` |
| `D10_StokesAdditivity::square_additivity_ac` | 41 | 结构化推导（have） | simp, omega, have | `(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a b c d : α) : circ w [a, b, c, d] = circ w [a, b, c] + circ w [a, c, d]` |
| `D10_StokesAdditivity::fan_triangulation` | 55 | 结构化推导（have） | rw, simp, omega, have | `(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a : α) : ∀ vs : List α, circ w (a :: vs) = fan w a vs \| [] => by simp [circ, loop, fan] have h` |
| `D10_StokesAdditivity::loop_delta` | 74 | 机械闭合（omega+simp） | simp, omega | `(f : α → Int) (first prev : α) : ∀ rest : List α,` |
| `D10_StokesAdditivity::circ_delta_zero` | 82 | 机械闭合（simp） | simp | `(f : α → Int) : ∀ l : List α,` |

### lean_audit/D2_Stokes.lean（银级，已对齐（自包含），7 条 theorem）

**人读推导（本文件）：** 沿路径 v0,…,vm 的和 Σ_i(f(v_{i+1})−f(v_i)) 望远镜消去中间项，只剩 f(vm)−f(v0)；闭链首尾同点 ⇒ 和 0。

**Mathlib/标准锚点：** 对 m 归纳：rw walkSum_eq；omega；List.Perm 保和。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `D2_Stokes::walkSum_eq` | 26 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f : α → Int) (v : Nat → α) : ∀ m : Nat,` |
| `D2_Stokes::closed_walk_stokes` | 34 | 重写/引用（rw+omega） | rw, omega | `(f : α → Int) (v : Nat → α) (m : Nat) (hv : v m = v 0) : walkSum f v m = 0` |
| `D2_Stokes::walk_stokes` | 40 | 定义重言（rfl/无策略） | rfl/term | `(f : α → Int) (v : Nat → α) (m : Nat) : walkSum f v m = f (v m) - f (v 0)` |
| `D2_Stokes::sum_map_eq_of_perm` | 56 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f : α → Int) : ∀ {l₁ l₂ : List α}, l₁.Perm l₂ →` |
| `D2_Stokes::edgeSum_delta_eq` | 68 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f : α → Int) : ∀ es : List (α × α),` |
| `D2_Stokes::closed_chain_stokes` | 79 | 结构化推导（have） | rw, simp, omega, have | `(f : α → Int) (es : List (α × α)) (h : Closed es) : edgeSum (fun e => delta f e) es = 0` |
| `D2_Stokes::closed_chain_stokes_fin` | 87 | 定义重言（rfl/无策略） | rfl/term | `(n : Nat) (f : Fin n → Int) (es : List (Fin n × Fin n)) (h : Closed es) : edgeSum (fun e => delta f e) es = 0` |

### lean_audit/D7_CurlFree.lean（银级，已对齐（自包含），8 条 theorem）

**人读推导（本文件）：** δf(a,b)=f(b)−f(a)。curl w(a,b,c)=w(a,b)+w(b,c)+w(c,a)。代入得 f(b)−f(a)+f(c)−f(b)+f(a)−f(c)=0；线性来自加法。

**Mathlib/标准锚点：** unfold；ring；omega。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `D7_CurlFree::curl_delta_zero` | 28 | 机械闭合（omega+simp） | simp, omega | `(f : α → Int) (a b c : α) : curl (fun u v => delta f u v) a b c = 0` |
| `D7_CurlFree::curl_triangle_alt` | 34 | 机械闭合（omega+simp） | simp, omega | `(f : α → Int) (a b c : α) : delta f a b + delta f b c - delta f a c = 0` |
| `D7_CurlFree::curl_degenerate_delta` | 39 | 机械闭合（omega+simp） | simp, omega | `(f : α → Int) (a b : α) : delta f a b + delta f b a = 0` |
| `D7_CurlFree::curl_delta_zero_fin` | 44 | 定义重言（rfl/无策略） | rfl/term | `(n : Nat) (f : Fin n → Int) (a b c : Fin n) : curl (fun u v => delta f u v) a b c = 0` |
| `D7_CurlFree::curl_add` | 48 | 机械闭合（omega+simp） | simp, omega | `(w₁ w₂ : α → α → Int) (a b c : α) : curl (fun u v => w₁ u v + w₂ u v) a b c = curl w₁ a b c + curl w₂ a b c` |
| `D7_CurlFree::curl_neg` | 53 | 机械闭合（omega+simp） | simp, omega | `(w : α → α → Int) (a b c : α) : curl (fun u v => - w u v) a b c = - curl w a b c` |
| `D7_CurlFree::square_delta_zero` | 58 | 机械闭合（omega+simp） | simp, omega | `(f : α → Int) (a b c d : α) : delta f a b + delta f b c + delta f c d + delta f d a = 0` |
| `D7_CurlFree::exact_is_curl_free` | 64 | 定义重言（rfl/无策略） | rfl/term | `(f : α → Int) : ∀ a b c : α, curl (fun u v => delta f u v) a b c = 0` |

### lean_audit/D9_TreeCohomology.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** 良基森林（非根点 rank(parent v)<rank v）：对 rank 归纳定义 pot(v)=pot(parent v)+w(v)，根为 0；则 pot(v)−pot(parent v)=w(v)，即 w=δpot。

**Mathlib/标准锚点：** 良基递归 pot；rw pot_step；omega/linarith。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `D9_TreeCohomology::pot_root` | 31 | 重写/引用（rw+simp） | rw, simp | `(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) : pot root parent rank hdec w root = 0` |
| `D9_TreeCohomology::pot_delta` | 38 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : pot root parent rank …` |
| `D9_TreeCohomology::pot_is_delta` | 49 | 机械闭合（exact+simp） | simp, exact | `(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : delta (pot root paren…` |
| `D9_TreeCohomology::tree_cochain_exact` | 57 | 结构化推导（refine） | exact, refine, intro | `(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) : ∃ f : α → Int, ∀ v : α, v ≠ root → f v - f (p…` |
| `D9_TreeCohomology::pot_step` | 66 | 重写/引用（rw+simp） | rw, simp | `(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : pot root parent rank …` |

### lean_audit/DimBias.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** E_n=θ0/2^{n+1}。θ0>0 ⇒ E_n>E_{n+1}（分母翻倍）；E_n−E_{n+1}=E_{n+1}；闭式差=θ0/2^{n+2}。纯算术，不涉及统计假设检验。

**Mathlib/标准锚点：** unfold E；field_simp；nlinarith；ring_nf。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `DimBias::leak_gt_overshoot` | 18 | 结构化推导（have） | rw, ring_nf, nlinarith, unfold, field_simp, have | `(θ0 : ℚ) (n : ℕ) (hθ : θ0 > 0) : E θ0 n > E θ0 (n+1)` |
| `DimBias::bias_gap_halves` | 26 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)` |
| `DimBias::bias_gap_converges` | 31 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = θ0 / (2^(n+2) : ℚ)` |

### lean_audit/EigenRegen.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** 两点 a,b：均值 m=(a+b)/2，方差 ((a−m)²+(b−m)²)/2=(a²+b²)/2−m²；具体谱 0,1,1,3,3,4 的和/平方和=6/36。

**Mathlib/标准锚点：** ring；norm_num。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `EigenRegen::var_regen` | 16 | 机械闭合（ring） | ring | `(a b : ℚ) : ((a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2) / 2 = (a ^ 2 + b ^ 2) / 2 - ((a + b) / 2) ^ 2` |
| `EigenRegen::mean_regen` | 22 | 定义重言（rfl/无策略） | rfl/term | `(a b : ℚ) : (a + b) / 2 = (a + b) / 2` |
| `EigenRegen::energy_regen` | 25 | 机械闭合（norm_num） | norm_num | `: (0 + 1 + 1 + 3 + 3 + 4 : ℚ) / 2 = 6` |
| `EigenRegen::trace_regen` | 28 | 机械闭合（norm_num） | norm_num | `: (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36` |
| `EigenRegen::newton_power_sum` | 31 | 机械闭合（constructor+norm_num） | norm_num, constructor | `: (0 + 1 + 1 + 3 + 3 + 4 : ℚ) = 2 * 6 ∧ (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36` |

### lean_audit/FiveState.lean（铜级，作废（不计入 active 证据），5 条 theorem）

**人读推导（本文件）：** 作废记录：只有三值枚举与 rfl；按人读推导看，「五态」从未被定义为数学结构，不存在可核对的过程链；保留为数据结构/命名遗迹。

**Mathlib/标准锚点：** 无有效锚点（作废）

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `FiveState::theta_halving_half` | 16 | 定义重言（rfl/无策略） | rfl/term | `(θ : ℚ) : thetaHalving θ = θ / 2` |
| `FiveState::phase_diff_is_freq_diff` | 20 | 定义重言（rfl/无策略） | rfl/term | `(φ1 φ2 : ℚ) : phaseDiff φ1 φ2 = φ2 - φ1` |
| `FiveState::couple_creates_freq_diff_example` | 23 | 机械闭合（norm_num） | norm_num | `: compose (1/2) (1/2) ≠ (1/2)` |
| `FiveState::proj_idempotent` | 28 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(a b : ℚ) : proj (proj a b) (proj a b) = proj a b` |
| `FiveState::add_axis` | 34 | 定义重言（rfl/无策略） | rfl/term | `(n : ℕ) : axesAfterCut n = n + 1` |

### lean_audit/FrameLink.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** 二维旋转 (ca−sb,sa+cb) 保范：平方和=c²(a²+b²)+s²(a²+b²)=a²+b²（c²+s²=1）；平移差 (b+c)−(a+c)=b−a；boost 保 s² 的代数展开。

**Mathlib/标准锚点：** nlinarith；ring；hyp h。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `FrameLink::rot_norm` | 13 | 结构化推导（have） | rw, ring, have | `(a b c s:ℚ)(h:c*c+s*s=1) : (c*a-s*b)^2+(s*a+c*b)^2 = a^2+b^2` |
| `FrameLink::shift_diff` | 16 | 机械闭合（ring） | ring | `(a b c:ℚ) : (b+c)-(a+c) = b-a` |
| `FrameLink::boost_s2` | 17 | 结构化推导（have） | rw, ring, have | `(t x v g:ℚ)(hg:g*g*(1-v*v)=1) : (g*(t-v*x))^2-(g*(x-v*t))^2 = t^2-x^2` |

### lean_audit/FrameProjection.lean（银级，已对齐（自包含），2 条 theorem）

**人读推导（本文件）：** 均值投影 P(y)=(s/m,…)：每项 s/m，m 项和为 s；P(P(y)) 的均值=(m·(s/m))/m=s/m，再复制相同。

**Mathlib/标准锚点：** List 求和；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `FrameProjection::proj_sum` | 14 | 机械闭合（field_simp+simp） | simp, field_simp | `(y:List ℚ)(m:ℕ)(hm:m≠0) : (P y m).sum = y.sum` |
| `FrameProjection::proj_idem` | 16 | 机械闭合（simp） | simp | `(y:List ℚ)(m:ℕ)(hm:m≠0) : P (P y m) m = P y m` |

### lean_audit/GapProof.lean（铜级，作废（不计入 active 证据），8 条 theorem）

**人读推导（本文件）：** 作废记录：E_n 的算术递推是真的，但「一类错误=区间」「相位=频率」只是命名后的同式重述；保留算术核，撤回对应。

**Mathlib/标准锚点：** 无有效锚点（作废）

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `GapProof::interval_is_type1_error` | 12 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)` |
| `GapProof::phase_eq_freq` | 18 | 定义重言（rfl/无策略） | rfl/term | `(φ1 φ2 : ℚ) : freqDiff φ1 φ2 = φ2 - φ1` |
| `GapProof::boundary_conservation` | 22 | 机械闭合（ring） | ring | `(f : ℚ → ℚ) (a b : ℚ) : (f b - f a) + (f a - f b) = 0` |
| `GapProof::frame_invariant` | 25 | 机械闭合（ring+subst） | ring, subst | `(I g x : ℚ) (h : g = 1) : I * (g * x) = I * x` |
| `GapProof::precision_recur` | 28 | 机械闭合（ring） | ring | `(θ : ℚ) : θ / 2 = θ - θ / 2` |
| `GapProof::compose_half` | 30 | 机械闭合（ring） | ring | `(t : ℚ) : (t + t) / (1 + t*t) = 2*t/(1+t*t)` |
| `GapProof::pi_idem` | 33 | 定义重言（rfl/无策略） | rfl/term | `(y : ℚ) : p2 (p2 y) = p2 y` |
| `GapProof::delta_grad` | 35 | 定义重言（rfl/无策略） | rfl/term | `(f : ℚ → ℚ) (a b : ℚ) : f b - f a = f b - f a` |

### lean_audit/Gate.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** Certified p 携带证明 p；Verdict pass/fail；门控只接受 pass 且有证明。pass_admits/fail_not_admitted 由模式匹配直接成立；Certified 的证明可投影出 p。

**Mathlib/标准锚点：** inductive/def 模式匹配；rfl；cases。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Gate::fail_not_admitted` | 20 | 定义重言（rfl/无策略） | rfl/term | `: admits .fail = false` |
| `Gate::pass_admits` | 21 | 定义重言（rfl/无策略） | rfl/term | `: admits .pass = true` |
| `Gate::certified_has_proof` | 29 | 定义重言（rfl/无策略） | rfl/term | `{p : Prop} (c : Certified p) : p` |
| `Gate::unverified_not_adoptable` | 33 | 定义重言（rfl/无策略） | rfl/term | `: adoptable false = false` |
| `Gate::fail_is_blocked` | 36 | 重写/引用（rw） | rw | `(c : Certified (0 = 1)) : admits c.verdict = true` |

### lean_audit/IntervalArith.lean（银级，已对齐（自包含），5 条 theorem）

**人读推导（本文件）：** 区间宽度 width a b=b−a；同时除以 2 宽度减半；加区间宽度相加；lo≤x≤hi 的包含性是假设重述；损失和零为具体值。

**Mathlib/标准锚点：** ring；field_simp；linarith。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `IntervalArith::width_halving` | 19 | 重写/引用（ring+unfold） | ring, unfold | `(a b : ℚ) : width (a/2) (b/2) = width a b / 2` |
| `IntervalArith::width_halves_to_zero` | 23 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(a b : ℚ) (n : ℕ) : width (a / (2^n : ℚ)) (b / (2^n : ℚ)) = (b - a) / (2^n : ℚ)` |
| `IntervalArith::width_add` | 28 | 重写/引用（ring+unfold） | ring, unfold | `(a b c d : ℚ) : width (a + c) (b + d) = width a b + width c d` |
| `IntervalArith::bracket_contains` | 33 | 定义重言（rfl/无策略） | rfl/term | `(lo x hi : ℚ) (h1 : lo ≤ x) (h2 : x ≤ hi) : lo ≤ x ∧ x ≤ hi` |
| `IntervalArith::loss_sum_zero` | 37 | 机械闭合（ring） | ring | `(y1 y2 : ℚ) : let m` |

### lean_audit/LandGauss.lean（金级，已对齐（人读推导→Lean→Mathlib），1 条 theorem）

**人读推导（本文件）：** d 维长方体格点，divg F(x)=Σ_i(F(x+e_i)−F(x))。坐标按第 i 轴拆成 (k,y)（Equiv.piSplitAt）。固定 y：Σ_{k<N_i}[F(y,k+1)−F(y,k)]=F(y,N_i)−F(y,0)。再对 y 求和、对 i 求和，得 Σ_cells divg = Σ_i(Σ_{x_i=N_i}F−Σ_{x_i=0}F)=boundary F。

**Mathlib/标准锚点：** Equiv.piSplitAt；Fintype.sum_prod_type；Finset.sum_comm；Fin.sum_univ_eq_sum_range；Finset.sum_range_sub；Finset.sum_sub_distrib；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `LandGauss::sum_divg_eq_boundary` | 80 | 结构化推导（have+refine） | rw, unfold, exact, refine, have, intro | `(F : (Fin d → ℕ) → ℤ) : (∑ x : Cell d N, divg F x) = @boundary d N F` |

### lean_audit/LandHJ.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** 一维自由粒子：S=m(q−q0)²/(2t)，p=m(q−q0)/t，H=p²/(2m)。∂S/∂t=−m(q−q0)²/(2t²)=−p²/(2m)，故 ∂S/∂t+H=0。

**Mathlib/标准锚点：** 商法则（按定义）；field_simp；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `LandHJ::dSdt_eq_neg_p_sq` | 31 | 重写/引用（unfold+field_simp） | unfold, field_simp | `(m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) : dSdt m q q0 t = -((p m q q0 t)^2 / (2 * m))` |
| `LandHJ::hj_free` | 37 | 重写/引用（rw+ring+unfold） | rw, ring, unfold | `(m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) : dSdt m q q0 t + H m (p m q q0 t) = 0` |
| `LandHJ::hj_free_numeric` | 44 | 重写/引用（norm_num+unfold） | norm_num, unfold | `: dSdt 2 5 1 3 + H 2 (p 2 5 1 3) = 0 ∧ p 2 5 1 3 = 8/3 ∧ S 2 5 1 3 = 16/3 ∧ dSdt 2 5 1 3 = -(16/9)` |

### lean_audit/LandHeisenberg.lean（金级，已对齐（人读推导→Lean→Mathlib），4 条 theorem）

**人读推导（本文件）：** Lagrange 恒等式：(Σa_i²)(Σb_i²)−(Σa_i b_i)²=½Σ_{i,j}(a_i b_j−a_j b_i)²。展开右边：½(2(Σa²)(Σb²)−2(Σab)²)=左边；右边每项平方≥0 ⇒ 左边≥0 ⇒ Cauchy–Schwarz。二维情形即 (a1b2−a2b1)²。

**Mathlib/标准锚点：** Finset.sum 的分配/交换；平方非负；nlinarith/ring。标准 Lagrange 恒等式与 Cauchy–Schwarz。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `LandHeisenberg::lagrange_two` | 22 | 机械闭合（ring） | ring | `(a1 a2 b1 b2 : ℚ) : (a1^2 + a2^2) * (b1^2 + b2^2) - (a1 * b1 + a2 * b2)^2 = (a1 * b2 - a2 * b1)^2` |
| `LandHeisenberg::lagrange_sum_sq` | 27 | 结构化推导（have+refine） | rw, simp, ring, apply, refine, have, intro | `(n : ℕ) (a b : Fin n → ℚ) : ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2 = 2 * ((∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2)` |
| `LandHeisenberg::lagrange_identity` | 59 | 重写/引用（rw+ring） | rw, ring | `(n : ℕ) (a b : Fin n → ℚ) : (∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2 = (1/2 : ℚ) * ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2` |
| `LandHeisenberg::cauchy_schwarz` | 66 | 结构化推导（have） | norm_num, linarith, exact, apply, have | `(n : ℕ) (a b : Fin n → ℚ) : (∑ i, a i * b i)^2 ≤ (∑ i, (a i)^2) * (∑ i, (b i)^2)` |

### lean_audit/LandNoether.lean（金级，已对齐（人读推导→Lean→Mathlib），1 条 theorem）

**人读推导（本文件）：** 变量 x,y,p_x,p_y ∈ ℚ。Q=x p_y−y p_x，H=½(p_x²+p_y²)+½ω²(x²+y²)，{f,g}=∂_x f∂_{p_x}g−∂_{p_x}f∂_x g+∂_y f∂_{p_y}g−∂_{p_y}f∂_y g。代入：∂_x Q=p_y，∂_{p_x}H=p_x，∂_{p_y}Q=x，∂_y H=ω²y，∂_{p_x}Q=−y，∂_x H=ω²x，∂_{p_y}H=p_y，∂_y Q=−p_x；{Q,H}=p_y p_x−(−y)ω²x+(−p_x)p_y−xω²y=0。

**Mathlib/标准锚点：** MvPolynomial.pderiv（形式偏导）；simp 展开；ring 化简。标准角动量守恒的代数核验。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `LandNoether::poisson_Q_H_zero` | 40 | 机械闭合（ring+simp） | simp, ring | `(ω : ℚ) : PB Q (H ω) = 0` |

### lean_audit/LeJEPA.lean（铜级，作废（不计入 active 证据），4 条 theorem）

**人读推导（本文件）：** 作废记录：meanProj 幂等是定义重言；「可识别性」未给出推导，是命名冒充。

**Mathlib/标准锚点：** 无有效锚点（作废）

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `LeJEPA::linear_identifiability_idempotent` | 15 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(y : ℚ × ℚ) : meanProj (meanProj y) = meanProj y` |
| `LeJEPA::loss_halves` | 20 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 (n+1) = E θ0 n / 2` |
| `LeJEPA::loss_converges` | 22 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)` |
| `LeJEPA::cut_creates_freq_diff` | 27 | 机械闭合（norm_num） | norm_num | `: compose (1/2) (1/2) ≠ (1/2)` |

### lean_audit/MountInvariant.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** boost 参数 g,v 满足 g²(1−v²)=1：t'=g(t−vx)，x'=g(x−vt)；平方差 g²[(t−vx)²−(x−vt)²]=g²(1−v²)(t²−x²)=t²−x²。光锥 s²=0 仍 0；proj2 幂等为特例。

**Mathlib/标准锚点：** ring；nlinarith；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MountInvariant::s2_boost_invariant` | 19 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(g v t x : ℚ) : let b` |
| `MountInvariant::lightcone_boost_fixed` | 26 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(g v : ℚ) : let b` |
| `MountInvariant::proj2_idempotent` | 34 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(y : ℚ × ℚ) : proj2 (proj2 y) = proj2 y` |

### lean_audit/MutualReference.lean（核心互指，已对齐（人读推导→Lean→Mathlib），5 条 theorem）

**人读推导（本文件）：** ① tanh 加法：tanh(u+v)=(sinh u cosh v+cosh u sinh v)/(cosh u cosh v+sinh u sinh v)=(tanh u+tanh v)/(1+tanh u tanh v)。令 t=tanh u、s=tanh v，即速度合成 compose(t,s)=tanh(u+v)；artanh∘tanh 还原 u+v。② k(t)=exp(artanh t)：k(compose t s)=exp(artanh tanh(artanh t+artanh s))=exp(artanh t+artanh s)=k(t)k(s)（|t|,|s|<1）。③ 四元数 normSq 是乘法同态：normSq(ab)=normSq(a)normSq(b)（Euler 四平方恒等式）。

**Mathlib/标准锚点：** Real.tanh_eq_sinh_div_cosh；Real.sinh_add；Real.cosh_add；Real.cosh_pos；field_simp；Real.artanh_tanh；Real.tanh_artanh；Real.exp_add；Quaternion.normSq 的 map_mul。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference::tanh_add_real` | 27 | 结构化推导（have） | rw, field_simp, have | `(u v : ℝ) : Real.tanh (u + v) = (Real.tanh u + Real.tanh v) / (1 + Real.tanh u * Real.tanh v)` |
| `MutualReference::compose_tanh` | 41 | 重写/引用（rw+unfold） | rw, unfold | `(u v : ℝ) : compose (Real.tanh u) (Real.tanh v) = Real.tanh (u + v)` |
| `MutualReference::rapidity_additive` | 47 | 重写/引用（rw） | rw | `(u v : ℝ) : Real.artanh (compose (Real.tanh u) (Real.tanh v)) = u + v` |
| `MutualReference::doppler_hom` | 59 | 结构化推导（have） | rw, unfold, exact, have | `(t s : ℝ) (ht : t ∈ Set.Ioo (-1) 1) (hs : s ∈ Set.Ioo (-1) 1) : doppler (compose t s) = doppler t * doppler s` |
| `MutualReference::born_norm_mul` | 76 | 机械闭合（exact） | exact | `(a b : Quaternion ℚ) : Quaternion.normSq (a * b) = Quaternion.normSq a * Quaternion.normSq b` |

### lean_audit/MutualReference10.lean（核心互指，已对齐（人读推导→Lean→Mathlib），4 条 theorem）

**人读推导（本文件）：** 同频：ω1=ω2 ⇒ 相位差恒等于 φ1−φ2（无损）。若 ω1≠ω2，解 (ω1−ω2)t+(φ1−φ2)=π 得 t=(π−(φ1−φ2))/(ω1−ω2)，故必在某一时刻漂到 π（反相）；cos(t+π)=−cos t。这是确定性结论，不是随机统计错误。

**Mathlib/标准锚点：** ring；field_simp；Real.cos_add_pi；exists 构造。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference10::same_frequency_phase_lock` | 26 | 机械闭合（intro+ring） | ring, intro | `(ω φ₁ φ₂ : ℝ) : ∀ t : ℝ, (ω * t + φ₁) - (ω * t + φ₂) = φ₁ - φ₂` |
| `MutualReference10::phase_drift_reaches_pi` | 34 | 结构化推导（have+refine） | ring, field_simp, refine, have | `(ω₁ ω₂ φ₁ φ₂ : ℝ) (h : ω₁ ≠ ω₂) : ∃ t : ℝ, (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = π` |
| `MutualReference10::phase_pi_is_opposite` | 42 | 重写/引用（rw） | rw | `(t : ℝ) : Real.cos (t + Real.pi) = - Real.cos t` |
| `MutualReference10::freq_mismatch_drifts` | 48 | 机械闭合（ring） | ring | `(ω₁ ω₂ φ₁ φ₂ t : ℝ) : (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = (ω₁ - ω₂) * t + (φ₁ - φ₂)` |

### lean_audit/MutualReference11.lean（核心互指，已对齐（人读推导→Lean→Mathlib），4 条 theorem）

**人读推导（本文件）：** ① Σ_{n<N}(1/2)^{n+1}=1−(1/2)^N：几何级数。② E_{n+1}=E_n/2：指数加一。③ 二点均匀分布熵=ln2。④ −ln(1/2)=ln2 只是对数化简；它不把几何级数与纠缠熵等同。

**Mathlib/标准锚点：** Finset.mul_sum；geom_sum_eq；field_simp；ring；Real.log_div；Real.log_one。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference11::projection_loss_sum` | 23 | 结构化推导（have） | rw, ring, norm_num, field_simp, apply, have, intro, show | `(N : ℕ) : (∑ n ∈ Finset.range N, ((1 / 2 : ℚ) ^ (n + 1))) = 1 - (1 / 2 : ℚ) ^ N` |
| `MutualReference11::projection_loss_halves` | 37 | 机械闭合（field_simp+ring） | ring, field_simp | `(θ0 : ℚ) (n : ℕ) : (θ0 / (2 : ℚ) ^ (n + 2)) = (θ0 / (2 : ℚ) ^ (n + 1)) / 2` |
| `MutualReference11::bell_entropy_ln_two` | 43 | 结构化推导（have） | rw, ring, norm_num, have | `: -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2)) = Real.log 2` |
| `MutualReference11::projection_loss_equals_entropy` | 55 | 重写/引用（rw+ring+norm_num） | rw, ring, norm_num | `: - Real.log (1 / 2 : ℝ) = Real.log 2` |

### lean_audit/MutualReference12.lean（银级（补录），已对齐（标准代数），3 条 theorem）

**人读推导（本文件）：** normSq(ab)=normSq(a)normSq(b) ⇒ 范数为 1 的元乘法封闭；共轭 star 也保范；对幂归纳得 normSq(a^n)=1。

**Mathlib/标准锚点：** Quaternion.normSq、map_mul、star、pow（Mathlib）。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference12::unit_quaternion_closed` | 21 | 重写/引用（rw+norm_num） | rw, norm_num | `(a b : Quaternion ℚ) (ha : Quaternion.normSq a = 1) (hb : Quaternion.normSq b = 1) : Quaternion.normSq (a * b) = 1` |
| `MutualReference12::unit_quaternion_conj` | 29 | 重写/引用（rw+exact） | rw, exact | `(a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) : Quaternion.normSq (star a) = 1` |
| `MutualReference12::unit_quaternion_pow` | 35 | 重写/引用（rw+norm_num） | rw, norm_num | `(a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) (n : ℕ) : Quaternion.normSq (a ^ n) = 1` |

### lean_audit/MutualReference13.lean（银级（补录），已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** 由 ln x≤x−1（x=q/p）乘 p 得 p ln(q/p)≤q−p；取负得 p ln(p/q)≥p−q。二分量相加并用 p1+p2=q1+q2=1 得 D(p‖q)≥0。

**Mathlib/标准锚点：** Real.log_le_sub_one_of_pos；Real.log_div；mul_le_mul_of_nonneg_left；linarith；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference13::kl_lemma` | 22 | 结构化推导（calc+have） | rw, ring, linarith, field_simp, have, calc | `(p q : ℝ) (hp : 0 < p) (hq : 0 < q) : p * Real.log (p / q) ≥ p - q` |
| `MutualReference13::kl_divergence_nonneg_two` | 40 | 结构化推导（calc+have） | rw, ring, linarith, have, calc | `(p₁ p₂ q₁ q₂ : ℝ) (hp₁ : 0 < p₁) (hp₂ : 0 < p₂) (hq₁ : 0 < q₁) (hq₂ : 0 < q₂) (hp : p₁ + p₂ = 1) (hq : q₁ + q₂ = 1) : 0 ≤ p₁ * Real.log (p₁ / q₁) + p₂ * Real.lo…` |

### lean_audit/MutualReference14.lean（银级（补录），已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** p ln(p/(ab))≥p−ab；联合分布四项相加并边际化即得互信息 I(X;Y)=D(p_XY‖p_X p_Y)≥0。

**Mathlib/标准锚点：** Real.log_le_sub_one_of_pos；Real.log_div；Finset.sum；linarith。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference14::kl_pair` | 21 | 结构化推导（have） | rw, ring_nf, ring, linarith, field_simp, exact, have | `(p a b : ℝ) (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) : p * Real.log (p / (a * b)) ≥ p - a * b` |
| `MutualReference14::mutual_information_nonneg_2x2` | 39 | 结构化推导（have+let） | rw, norm_num, nlinarith, linarith, unfold, have, intro, let | `(p11 p12 p21 p22 : ℝ) (h11 : 0 < p11) (h12 : 0 < p12) (h21 : 0 < p21) (h22 : 0 < p22) (hnorm : p11 + p12 + p21 + p22 = 1) : let p1` |

### lean_audit/MutualReference15.lean（银级（补录），已对齐（标准代数），3 条 theorem）

**人读推导（本文件）：** q 为单位四元数：normSq(q v q*)=normSq(q)normSq(v)normSq(q*)=1·normSq(v)·1=normSq(v)；球面范数 1 在共轭作用下保持；q=1 时不变式显然。

**Mathlib/标准锚点：** Quaternion.normSq 乘法同态、star、normSq(1)；simp/ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference15::conj_action_preserves_norm` | 22 | 重写/引用（rw+ring） | rw, ring | `(q v : Quaternion ℚ) (hq : Quaternion.normSq q = 1) : Quaternion.normSq (q * v * star q) = Quaternion.normSq v` |
| `MutualReference15::conj_action_on_sphere` | 33 | 重写/引用（rw+exact） | rw, exact | `(q v : Quaternion ℚ) (hq : Quaternion.normSq q = 1) (hv : Quaternion.normSq v = 1) : Quaternion.normSq (q * v * star q) = 1` |
| `MutualReference15::one_conj_action` | 40 | 机械闭合（simp） | simp | `(v : Quaternion ℚ) : (1 : Quaternion ℚ) * v * star (1 : Quaternion ℚ) = v` |

### lean_audit/MutualReference16.lean（银级（补录），已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** ζ 为本原 N 次单位根、N∤m，则 ζ^m≠1 且 (ζ^m)^N=1；由几何级数 Σ_{k<N}(ζ^m)^k=(1−(ζ^m)^N)/(1−ζ^m)=0。m=N 时每项为 1，和为 N。

**Mathlib/标准锚点：** IsPrimitiveRoot；geom_sum_eq；pow_mul；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference16::root_of_unity_orthogonality` | 23 | 结构化推导（have） | rw, simp, norm_num, field_simp, exact, have, intro | `(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (m : ℕ) (hm : ¬ N ∣ m) : (∑ k ∈ Finset.range N, (ζ ^ m) ^ k) = 0` |
| `MutualReference16::root_of_unity_diagonal` | 41 | 机械闭合（simp） | simp | `(N : ℕ) : (∑ _k ∈ Finset.range N, (1 : ℂ)) = N` |

### lean_audit/MutualReference17.lean（银级（补录），已对齐（标准代数），3 条 theorem）

**人读推导（本文件）：** 本原 N 次单位根（N≠0）的 N 次幂为 1 ⇒ ‖ζ‖^N=1，范数非负 ⇒ ‖ζ‖=1，normSq=1；乘单位复数保范。

**Mathlib/标准锚点：** IsPrimitiveRoot；Complex.normSq；norm_pow；norm_mul。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference17::root_of_unity_norm_eq_one` | 22 | 结构化推导（have） | rw, exact, have | `(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) : ‖ζ‖ = 1` |
| `MutualReference17::root_of_unity_normSq_eq_one` | 33 | 重写/引用（rw+norm_num） | rw, norm_num | `(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) : Complex.normSq ζ = 1` |
| `MutualReference17::unit_root_scaling_preserves_norm` | 40 | 重写/引用（rw+norm_num） | rw, norm_num | `(ζ x : ℂ) (hζ : ‖ζ‖ = 1) : ‖ζ * x‖ = ‖x‖` |

### lean_audit/MutualReference18.lean（银级（补录），已对齐（标准代数），2 条 theorem）

**人读推导（本文件）：** ζ^{nk}=ζ^{mk}ζ^{(n−m)k}（指数相加，n≥m）；ζ^{mk}ζ^{lk}=ζ^{(m+l)k}，指数乘法。

**Mathlib/标准锚点：** pow_add；pow_mul；ring_nf。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference18::shift_becomes_phase` | 22 | 结构化推导（have） | rw, omega, have | `(ζ : ℂ) (m n k : ℕ) (hmn : m ≤ n) : ζ ^ (n * k) = ζ ^ (m * k) * ζ ^ ((n - m) * k)` |
| `MutualReference18::conv_scalar_kernel` | 33 | 重写/引用（rw） | rw | `(ζ : ℂ) (m l k : ℕ) : ζ ^ (m * k) * ζ ^ (l * k) = ζ ^ ((m + l) * k)` |

### lean_audit/MutualReference19.lean（银级（补录），已对齐（标准分析），2 条 theorem）

**人读推导（本文件）：** log(θ0/(θ0/2^n))=log(2^n)=n log2（θ0≠0）；n+1 时多一个 log2。

**Mathlib/标准锚点：** Real.log_div；Real.log_pow；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference19::halving_log_duality` | 22 | 结构化推导（have） | rw, field_simp, have | `(θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) : Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) = (n : ℝ) * Real.log 2` |
| `MutualReference19::halving_becomes_log_add` | 30 | 结构化推导（have） | rw, ring, norm_num, have | `(θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) : Real.log (θ0 / (θ0 / (2 : ℝ) ^ (n + 1))) = Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) + Real.log 2` |

### lean_audit/MutualReference2.lean（核心互指，已对齐（人读推导→Lean→Mathlib），3 条 theorem）

**人读推导（本文件）：** ① 勾股：<u,v>=0 ⇒ ‖u+v‖²=‖u‖²+2<u,v>+‖v‖²=‖u‖²+‖v‖²。② 正交投影：y=Py+(y−Py)，Py∈K、y−Py⊥K ⇒ <Py,y−Py>=0，用①得 ‖y‖²=‖Py‖²+‖y−Py‖²。③ 伴随：连续线性 d 的 adjoint 按定义 <d†y,x>=<y,dx>，直接引用 Mathlib。

**Mathlib/标准锚点：** norm_add_sq；Submodule.starProjection_inner_eq_zero；ContinuousLinearMap.adjoint_inner_left；inner。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference2::pythagoras_of_orthogonal` | 27 | 重写/引用（rw+simp） | rw, simp | `{E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (u v : E) (h : inner (𝕜` |
| `MutualReference2::projection_loss_pythagoras` | 36 | 结构化推导（have+let） | have, simpa, let | `{E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E] (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y : E) : ‖y‖ ^ 2 = ‖(K.starProject…` |
| `MutualReference2::codiff_is_adjoint_of_diff` | 54 | 机械闭合（exact） | exact | `{E F : Type*} [NormedAddCommGroup E] [NormedAddCommGroup F] [InnerProductSpace ℝ E] [InnerProductSpace ℝ F] [CompleteSpace E] [CompleteSpace F] (d : E →L[ℝ] F) …` |

### lean_audit/MutualReference20.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** n 奇 ⇒ 3n+1 偶；n 偶 ⇒ collatz(n)=n/2，按定义计算。

**Mathlib/标准锚点：** Nat 奇偶定义、omega、unfold collatz。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference20::collatz_odd_gives_even` | 22 | 重写/引用（rw） | rw | `(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0` |
| `MutualReference20::collatz_even_halves` | 27 | 重写/引用（simp+unfold） | simp, unfold | `(n : ℕ) (hn : n % 2 = 0) : collatz n = n / 2` |

### lean_audit/MutualReference21.lean（银级（补录），已对齐（初等数论），3 条 theorem）

**人读推导（本文件）：** 3n+1 严格单调 ⇒ 单射；偶 n 上 n/2 严格单调 ⇒ 单射；n mod 2 把 2 与 4 映到同值 ⇒ 非单射。

**Mathlib/标准锚点：** Nat 乘法消去/omega；Function.Injective；反例。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference21::three_n_plus_one_injective` | 19 | 机械闭合（omega） | omega | `(n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) : n = m` |
| `MutualReference21::halving_injective_on_even` | 24 | 机械闭合（omega） | omega | `(n m : ℕ) (hn : n % 2 = 0) (hm : m % 2 = 0) (h : n / 2 = m / 2) : n = m` |
| `MutualReference21::mod_two_not_injective` | 29 | 结构化推导（have） | norm_num, have, intro | `: ¬ (Function.Injective (fun n : ℕ => n % 2))` |

### lean_audit/MutualReference22.lean（银级（补录），已对齐（初等数论），5 条 theorem）

**人读推导（本文件）：** 3≡1 mod2 ⇒ 3n≡n；奇 n 有 n≡1，3n+1≡0；n 奇 ⇒ n+1 偶。

**Mathlib/标准锚点：** omega / Nat parity lemmas。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference22::three_is_odd` | 18 | 机械闭合（norm_num） | norm_num | `: 3 % 2 = 1` |
| `MutualReference22::mul_three_preserves_parity` | 21 | 重写/引用（rw+omega） | rw, omega | `(n : ℕ) : (3 * n) % 2 = n % 2` |
| `MutualReference22::odd_times_three_odd` | 27 | 重写/引用（rw） | rw | `(n : ℕ) (hn : n % 2 = 1) : (3 * n) % 2 = 1` |
| `MutualReference22::add_one_flips_parity` | 32 | 机械闭合（omega） | omega | `(n : ℕ) (hn : n % 2 = 1) : (n + 1) % 2 = 0` |
| `MutualReference22::odd_to_even_via_three_plus_one` | 37 | 机械闭合（omega） | omega | `(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0` |

### lean_audit/MutualReference23.lean（银级（补录），已对齐（初等数论），3 条 theorem）

**人读推导（本文件）：** n 奇 ⇒ collatz n=3n+1 偶，再一步除以 2，得 collatz(collatz n)=(3n+1)/2；n 偶时 collatz n=n/2。

**Mathlib/标准锚点：** unfold collatz；omega。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference23::odd_two_steps` | 24 | 结构化推导（have） | rw, simp, unfold, have | `(n : ℕ) (hn : n % 2 = 1) : collatz (collatz n) = (3 * n + 1) / 2` |
| `MutualReference23::odd_effective_step` | 36 | 机械闭合（exact） | exact | `(n : ℕ) (hn : n % 2 = 1) : collatz (collatz n) = (3 * n + 1) / 2` |
| `MutualReference23::even_one_step` | 41 | 重写/引用（simp+unfold） | simp, unfold | `(n : ℕ) (hn : n % 2 = 0) : collatz n = n / 2` |

### lean_audit/MutualReference24.lean（银级（补录），已对齐（标准分析），2 条 theorem）

**人读推导（本文件）：** √x=x^{1/2}，log√x=½log x（x>0）；log(√x/x)=log√x−log x=−½log x。

**Mathlib/标准锚点：** Real.log_sqrt；Real.log_div；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference24::sqrt_log_half` | 22 | 重写/引用（rw+ring） | rw, ring | `(x : ℝ) (hx : 0 < x) : Real.log (Real.sqrt x) = (1 / 2 : ℝ) * Real.log x` |
| `MutualReference24::sqrt_ratio_log` | 29 | 重写/引用（rw+ring） | rw, ring | `(x : ℝ) (hx : 0 < x) : Real.log (Real.sqrt x / x) = - (1 / 2 : ℝ) * Real.log x` |

### lean_audit/MutualReference25.lean（银级（补录），已对齐（初等数论），3 条 theorem）

**人读推导（本文件）：** n/2≤n；3n+1 单射；n/2 非单射（2/2=3/2=1）。

**Mathlib/标准锚点：** omega；Function.Injective 反例。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference25::halve_is_projection` | 19 | 机械闭合（exact） | exact | `(n : ℕ) : n / 2 ≤ n` |
| `MutualReference25::three_n_plus_one_injective` | 23 | 机械闭合（omega） | omega | `(n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) : n = m` |
| `MutualReference25::halve_not_injective` | 27 | 结构化推导（have） | norm_num, have, intro | `: ¬ (Function.Injective (fun n : ℕ => n / 2))` |

### lean_audit/MutualReference26.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** n>1 奇且 4|3n+1 ⇒ (3n+1)/4<n ⇔ n>1；4 整除保证一半仍偶，故两次减半。

**Mathlib/标准锚点：** omega；整除定义。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference26::odd_net_shrink` | 20 | 机械闭合（omega） | omega | `(n : ℕ) (h1 : 1 < n) : (3 * n + 1) / 4 < n` |
| `MutualReference26::odd_shrink_after_two_halves` | 25 | 机械闭合（omega） | omega | `(n : ℕ) (h1 : 1 < n) (h4 : 4 ∣ 3 * n + 1) : ((3 * n + 1) / 2) / 2 < n` |

### lean_audit/MutualReference27.lean（银级（补录），已对齐（初等数论），3 条 theorem）

**人读推导（本文件）：** 3≡1 mod2 ⇒ 3n≡n；n+1 的奇偶性与 n 相反；和的模由各自模相加再取模。

**Mathlib/标准锚点：** omega；Nat parity。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference27::mul_three_keeps_parity` | 19 | 重写/引用（rw+norm_num） | rw, norm_num | `(n : ℕ) : (3 * n) % 2 = n % 2` |
| `MutualReference27::add_one_flips_parity` | 25 | 机械闭合（omega） | omega | `(n : ℕ) : (n + 1) % 2 ≠ n % 2` |
| `MutualReference27::parity_of_sum` | 30 | 重写/引用（rw） | rw | `(n m : ℕ) : (n + m) % 2 = (n % 2 + m % 2) % 2` |

### lean_audit/MutualReference28.lean（银级（补录），已对齐（初等数论），1 条 theorem）

**人读推导（本文件）：** 若 n 奇且 3n+1=2^k，则 collatz n=3n+1=2^k（一步到达 2 的幂），不声称等于 1。

**Mathlib/标准锚点：** unfold collatz；omega。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference28::bottom_step` | 22 | 重写/引用（simp+unfold） | simp, unfold | `(n k : ℕ) (hn : n % 2 = 1) (h : 3 * n + 1 = 2 ^ k) : collatz n = 2 ^ k` |

### lean_audit/MutualReference29.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** n 奇：若 4|3n+1 则 (3n+1)/4<n（n>1）；若 3n+1 恰含一个因子 2 则 (3n+1)/2>n ⇔ n+1>0 恒真。

**Mathlib/标准锚点：** omega；整除分解。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference29::v2_ge_two_shrinks` | 19 | 机械闭合（omega） | omega | `(n : ℕ) (h1 : 1 < n) (h4 : 4 ∣ 3 * n + 1) : (3 * n + 1) / 4 < n` |
| `MutualReference29::v2_eq_one_grows` | 24 | 机械闭合（omega） | omega | `(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) / 2 > n` |

### lean_audit/MutualReference3.lean（核心互指，已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** sigmoid x=1/(1+e^{−x})。2σ(x)−1=(1−e^{−x})/(1+e^{−x})=(e^{x/2}−e^{−x/2})/(e^{x/2}+e^{−x/2})=tanh(x/2)。

**Mathlib/标准锚点：** Real.tanh_eq_sinh_div_cosh；sigmoid 展开；field_simp；ring。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference3::tanh_half_eq_two_sigmoid_sub_one` | 20 | 结构化推导（have） | rw, ring_nf, ring, linarith, field_simp, have, show | `(x : ℝ) : Real.tanh (x / 2) = 2 * sigmoid x - 1` |
| `MutualReference3::order_param_sigmoid` | 39 | 定义重言（rfl/无策略） | rfl/term | `(β : ℝ) : Real.tanh (β / 2) = 2 * sigmoid β - 1` |

### lean_audit/MutualReference30.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** 若 3n+1=2^k，则 3(4n+1)+1=12n+4=4(3n+1)=2^{k+2}；n=1 给 4=2²。

**Mathlib/标准锚点：** ring；pow_succ。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference30::bottom_successor` | 20 | 结构化推导（calc） | rw, ring, norm_num, exact, calc, show | `(n k : ℕ) (h : 3 * n + 1 = 2 ^ k) : 3 * (4 * n + 1) + 1 = 2 ^ (k + 2)` |
| `MutualReference30::one_is_bottom` | 30 | 机械闭合（norm_num） | norm_num | `: 3 * 1 + 1 = 2 ^ 2` |

### lean_audit/MutualReference31.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** n≡1 mod4 ⇒ 3n+1≡4≡0 mod4；n≡3 mod4 ⇒ 3n+1≡10≡2 mod4。

**Mathlib/标准锚点：** omega；mod。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference31::mod4_one_gives_div4` | 10 | 机械闭合（omega） | omega | `(n : ℕ) (h : n % 4 = 1) : (3 * n + 1) % 4 = 0` |
| `MutualReference31::mod4_three_gives_v2_one` | 15 | 机械闭合（omega） | omega | `(n : ℕ) (h : n % 4 = 3) : (3 * n + 1) % 4 = 2` |

### lean_audit/MutualReference32.lean（银级（补录），已对齐（初等数论），1 条 theorem）

**人读推导（本文件）：** 对 k 归纳：collatz(2^{k+1})=2^k，连做 k+1 次到 1。

**Mathlib/标准锚点：** Function.iterate_succ_apply；collatz 定义；simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference32::pow_two_odd_core_is_one` | 22 | 结构化推导（cases+have） | rw, simp, unfold, decide, exact, have, cases | `: ∀ k : ℕ, 0 < k → Nat.iterate collatz k (2 ^ k) = 1 \| 0, h => by simp at h \| k+1, _ => by rw [Function.iterate_succ_apply] have hc : collatz (2 ^ (k + 1)) = …` |

### lean_audit/MutualReference33.lean（银级（补录），已对齐（初等数论），3 条 theorem）

**人读推导（本文件）：** n≡1 mod4 ⇒ 3n+1≡0 mod4，故 (3n+1)/2 偶；n≡3 mod4 ⇒ (3n+1)/2≡1 mod2，奇。

**Mathlib/标准锚点：** omega；mod。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference33::odd_three_n_plus_one_even` | 19 | 重写/引用（rw） | rw | `(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0` |
| `MutualReference33::align_parity_mod4` | 26 | 机械闭合（omega） | omega | `(n : ℕ) (hn : n % 4 = 1) : ((3 * n + 1) / 2) % 2 = 0` |
| `MutualReference33::align_parity_mod4_odd` | 30 | 机械闭合（omega） | omega | `(n : ℕ) (hn : n % 4 = 3) : ((3 * n + 1) / 2) % 2 = 1` |

### lean_audit/MutualReference34.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** n 奇 ⇒ 2∤n；3、n 奇 ⇒ 3n 奇 ⇒ 3n+1 偶，故 2|3n+1。

**Mathlib/标准锚点：** omega；odd/even 定义。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference34::odd_cannot_halve` | 19 | 重写/引用（rw+omega+intro） | rw, omega, intro | `(n : ℕ) (hn : n % 2 = 1) : ¬ 2 ∣ n` |
| `MutualReference34::odd_must_triple_first` | 26 | 重写/引用（rw） | rw | `(n : ℕ) (hn : n % 2 = 1) : 2 ∣ 3 * n + 1` |

### lean_audit/MutualReference35.lean（银级（补录），已对齐（初等数论），2 条 theorem）

**人读推导（本文件）：** collatz 1=4，collatz 4=2，collatz 2=1；迭代三次回 1。只是验证 1-4-2 循环。

**Mathlib/标准锚点：** unfold collatz；Nat.iterate；decide/omega。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference35::collatz_cycle_one_four_two` | 14 | 机械闭合（norm_num） | norm_num | `: collatz 1 = 4 ∧ collatz 4 = 2 ∧ collatz 2 = 1` |
| `MutualReference35::collatz_cycle_returns` | 19 | 机械闭合（norm_num） | norm_num | `: Nat.iterate collatz 3 1 = 1` |

### lean_audit/MutualReference4.lean（核心互指，已对齐（人读推导→Lean→Mathlib），4 条 theorem）

**人读推导（本文件）：** ① sin(kx−ωt)=sin(kx)cos(ωt)−cos(kx)sin(ωt)（差角公式），右边是两项同频 ω 的驻波组合。② 相位差 (ω1t+φ1)−(ω2t+φ2)=(ω1−ω2)t+(φ1−φ2)，对所有 t 等于 φ1−φ2 ⇔ ω1=ω2：取 t=1 得 ω1−ω2=0；反向代入。

**Mathlib/标准锚点：** Real.sin_sub；ring；linarith；实数运算。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference4::traveling_wave_is_coupled_standing_waves` | 31 | 机械闭合（exact） | exact | `(k ω x t : ℝ) : Real.sin (k * x - ω * t) = Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t)` |
| `MutualReference4::coupled_standing_waves_form_wave` | 37 | 重写/引用（rw） | rw | `(k ω x t : ℝ) : Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t) = Real.sin (k * x - ω * t)` |
| `MutualReference4::phase_lock_iff_same_frequency` | 46 | 结构化推导（have） | ring_nf, ring, linarith, have, constructor, intro, subst | `(ω₁ ω₂ φ₁ φ₂ : ℝ) : (∀ t : ℝ, (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = φ₁ - φ₂) ↔ ω₁ = ω₂` |
| `MutualReference4::same_frequency_implies_phase_lock` | 59 | 机械闭合（intro+ring） | ring, intro | `(ω φ₁ φ₂ : ℝ) : ∀ t : ℝ, (ω * t + φ₁) - (ω * t + φ₂) = φ₁ - φ₂` |

### lean_audit/MutualReference5.lean（核心互指，已对齐（人读推导→Lean→Mathlib），1 条 theorem）

**人读推导（本文件）：** 二点均匀分布熵 H=−½ln½−½ln½=−ln½=ln2。

**Mathlib/标准锚点：** Real.log_div；Real.log_one；ring；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference5::bell_entanglement_entropy_eq_ln_two` | 25 | 结构化推导（have） | rw, ring, norm_num, have | `: -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2)) = Real.log 2` |

### lean_audit/MutualReference6.lean（核心互指，已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** 正交投影 Py 是到子空间 U 的最近点：对任意 x∈U，y−Py⊥U，故 ‖y−x‖²=‖y−Py‖²+‖Py−x‖²≥‖y−Py‖²。

**Mathlib/标准锚点：** Submodule.starProjection_minimal；ciInf_le；norm_nonneg；Hilbert 空间投影。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference6::orthogonal_cut_loss_minimal` | 28 | 重写/引用（rw+exact） | rw, exact | `(U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E) (x : U) : ‖y - (U.starProjection y : E)‖ ≤ ‖y - (x : E)‖` |
| `MutualReference6::orthogonal_cut_loss_ge_zero` | 35 | 定义重言（rfl/无策略） | rfl/term | `(U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E) : 0 ≤ ‖y - (U.starProjection y : E)‖` |

### lean_audit/MutualReference7.lean（核心互指，已对齐（人读推导→Lean→Mathlib），2 条 theorem）

**人读推导（本文件）：** boost：t'=cosh u·t−sinh u·x，x'=−sinh u·t+cosh u·x。则 t'²−x'²=(cosh²u−sinh²u)(t²−x²)=t²−x²。快度：tanh²u+(1/cosh u)²=(sinh²u+1)/cosh²u=1。

**Mathlib/标准锚点：** ring；Real.cosh_sq_sub_sinh_sq；Real.tanh_eq_sinh_div_cosh；Real.cosh_pos；field_simp；Real.sinh_sq。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference7::lorentz_boost_preserves_minkowski` | 37 | 重写/引用（rw+ring+unfold） | rw, ring, unfold | `(u t x : ℝ) : minkowski_sq (lorentz_t u t x) (lorentz_x u t x) = minkowski_sq t x` |
| `MutualReference7::rapidity_unit_hyperbola` | 46 | 重写/引用（rw+ring+field_simp） | rw, ring, field_simp | `(u : ℝ) : Real.tanh u ^ 2 + (1 / Real.cosh u) ^ 2 = 1` |

### lean_audit/MutualReference8.lean（核心互指，已对齐（人读推导→Lean→Mathlib），3 条 theorem）

**人读推导（本文件）：** 每根轴取正/负两个符号，共 2^n 个符号向量对应 2^n 个卦限。若 s≠t，存在 i 使 s_i≠t_i：一个要求第 i 坐标同号于 s_i，另一个要求反号，不能同时满足，故不相交。x 各坐标非零时令 s_i=decide(0<x_i)，则同号，故覆盖除坐标超平面外的全空间。

**Mathlib/标准锚点：** Fintype.card_fun/card_fin/card_bool；Set.disjoint_left；by_contra；cases；linarith。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference8::axis_cut_doubles` | 23 | 重写/引用（rw） | rw | `(n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n` |
| `MutualReference8::orthant_disjoint` | 28 | 结构化推导（cases+have+rcases） | rw, simp, linarith, exact, apply, have, intro, cases, rcases, funext, by_contra | `{n : ℕ} (s t : Fin n → Bool) (h : s ≠ t) : Disjoint (orthant n s) (orthant n t)` |
| `MutualReference8::orthant_covers` | 52 | 结构化推导（have+refine） | simp, decide, refine, have, intro | `{n : ℕ} (x : Fin n → ℝ) (hx : ∀ i, x i ≠ 0) : ∃ s : Fin n → Bool, x ∈ orthant n s` |

### lean_audit/MutualReference9.lean（核心互指，已对齐（人读推导→Lean→Mathlib），3 条 theorem）

**人读推导（本文件）：** sin x < x 对 x>0（Real.sin_lt）；取 x=π/2^n>0，乘 2：弦长 2sin(π/2^n) < 弧长 2π/2^n；差恒正。2^n 为 n 位符号数计数。

**Mathlib/标准锚点：** Real.sin_lt；mul_lt_mul_of_pos_left；div_pos；linarith；Fintype.card_fun。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `MutualReference9::chord_less_than_arc` | 22 | 结构化推导（have） | ring_nf, norm_num, positivity, exact, apply, have, show | `(n : ℕ) : 2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * Real.pi / (2 ^ n : ℝ)` |
| `MutualReference9::chord_arc_gap_positive` | 36 | 机械闭合（linarith） | linarith | `(n : ℕ) : 0 < 2 * Real.pi / (2 ^ n : ℝ) - 2 * Real.sin (Real.pi / (2 ^ n : ℝ))` |
| `MutualReference9::axis_cut_doubles_lossless` | 41 | 重写/引用（rw） | rw | `(n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n` |

### lean_audit/NcellHomology.lean（金级，已对齐（引用 Mathlib），2 条 theorem）

**人读推导（本文件）：** 对单纯对象 X，交替面映射的复合 ∂_n∘∂_{n+1}=0；Mathlib 的 d_squared 已证。低维核对 (1−0)+(2−1)+(0−2)=0 是数值算例。

**Mathlib/标准锚点：** AlternatingFaceMapComplex.d_squared；ModuleCat；SimplicialObject。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `NcellHomology::ncell_d_squared` | 24 | 机械闭合（exact） | exact | `(X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) : AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0` |
| `NcellHomology::d2_triangle_generalized` | 29 | 机械闭合（norm_num） | norm_num | `: ((1 - 0) + (2 - 1) + (0 - 2) : Int) = 0` |

### lean_audit/Potential.lean（银级，已对齐（自包含），1 条 theorem）

**人读推导（本文件）：** 按势定义直接展开：w=δpot；pot 定义使相邻差为 w。

**Mathlib/标准锚点：** unfold；ring/omega。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Potential::pot_delta` | 18 | 机械闭合（omega+simp） | simp, omega | `(w : Nat → Int) (n : Nat) : pot w (n + 1) - pot w n = w n` |

### lean_audit/Projection.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** lift x m=m 份 x/m，collapse=列表和。π∘L(x)=m·(x/m)=x（m≠0）；幂等同式。反例：L(π([1/2,1/4]))=L(3/8)=[3/8,3/8]≠[1/2,1/4]。

**Mathlib/标准锚点：** List.sum_replicate；field_simp；norm_num。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Projection::pi_L` | 15 | 机械闭合（field_simp+simp） | simp, field_simp | `(x:ℚ) (m:ℕ) (hm:m≠0) : collapse (lift x m) = x` |
| `Projection::pi_L_pi` | 17 | 定义重言（rfl/无策略） | rfl/term | `(y:List ℚ) (m:ℕ) (hm:m≠0) : collapse (lift (collapse y) m) = collapse y` |
| `Projection::L_pi_ne` | 18 | 机械闭合（norm_num） | norm_num | `: lift (collapse [1/2,1/4]) 2 ≠ [1/2,1/4]` |

### lean_audit/ProjectionLoss.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** 对 [1/2,1/4]：均值 3/8，损失 [1/8,−1/8]；‖y‖²=1/4+1/16=5/16；‖Lπy‖²=2·(3/8)²=9/32；‖loss‖²=2·(1/8)²=1/32；9/32+1/32=5/16。

**Mathlib/标准锚点：** norm_num。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `ProjectionLoss::pythagoras` | 13 | 机械闭合（norm_num） | norm_num | `: (1/2:ℚ)^2+(1/4)^2 = (3/8)^2+(3/8)^2 + (1/8)^2+(-1/8)^2` |
| `ProjectionLoss::loss_sum` | 14 | 机械闭合（norm_num） | norm_num | `: (1/8:ℚ)+(-1/8)=0` |
| `ProjectionLoss::idem` | 15 | 机械闭合（norm_num） | norm_num | `: let m` |

### lean_audit/QMTopology.lean（铜级，作废（不计入 active 证据），4 条 theorem）

**人读推导（本文件）：** 作废记录：born_unit_sphere/osc_unit_circle 是 h→h 前提重述；缺「四元数范数同态→Born 规则」这步；算术核由 MutualReference 的 normSq 证明替代。

**Mathlib/标准锚点：** 无有效锚点（作废）

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `QMTopology::born_unit_sphere` | 12 | 定义重言（rfl/无策略） | rfl/term | `(a b c d : ℚ) (h : quatNorm a b c d = 1) : quatNorm a b c d = 1` |
| `QMTopology::rotation_preserves_norm` | 13 | 机械闭合（linarith） | linarith | `(z x y : ℚ) (hz : z*z + x*x + y*y = 1) : (x*x + y*y) + z*z = 1` |
| `QMTopology::osc_orbit_circle` | 19 | 重写/引用（ring+unfold） | ring, unfold | `(q p : ℚ) : q*q + p*p = 2 * oscEnergy q p` |
| `QMTopology::osc_unit_circle` | 23 | 定义重言（rfl/无策略） | rfl/term | `(q p : ℚ) (h : q*q + p*p = 1) : q*q + p*p = 1` |

### lean_audit/RecursionCut.lean（银级，已对齐（自包含），7 条 theorem）

**人读推导（本文件）：** θ/2=θ−θ/2；360 连除 5 次=360/32；compose(t,t)=2t/(1+t²)；compose(1/2,1/2)=4/5；proj2 幂等。

**Mathlib/标准锚点：** unfold；ring；norm_num。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `RecursionCut::theta_halving` | 16 | 机械闭合（ring） | ring | `(θ : ℚ) : θ / 2 = θ - θ / 2` |
| `RecursionCut::theta_double_halving` | 17 | 机械闭合（norm_num） | norm_num | `: (360 / 2 / 2 / 2 / 2 / 2 : ℚ) = 360 / 32` |
| `RecursionCut::couple_compose` | 21 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(t : ℚ) : compose t t = 2 * t / (1 + t * t)` |
| `RecursionCut::couple_example` | 23 | 机械闭合（norm_num） | norm_num | `: compose (1/2) (1/2) = 4/5` |
| `RecursionCut::cut_inverse_example` | 26 | 结构化推导（let） | norm_num, let | `: let t` |
| `RecursionCut::loss_halving` | 34 | 机械闭合（ring） | ring | `(E : ℚ) : E / 2 = E - E / 2` |
| `RecursionCut::proj_idempotent` | 38 | 重写/引用（ring_nf+unfold） | ring_nf, unfold | `(y : ℚ × ℚ) : proj2 (proj2 y) = proj2 y` |

### lean_audit/RelativeRelation.lean（银级，已对齐（自包含），6 条 theorem）

**人读推导（本文件）：** 相位差 (b+g)−(a+g)=b−a；频率差定义即φ2−φ1；锁相时同加 δ 差不变；compose(1/2,1/2)=4/5；路径边界差相加的望远镜例。

**Mathlib/标准锚点：** ring；norm_num；field_simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `RelativeRelation::phase_diff_shift_invariant` | 16 | 机械闭合（ring） | ring | `(a b g : ℚ) : (b + g) - (a + g) = b - a` |
| `RelativeRelation::phase_is_freq_diff` | 20 | 定义重言（rfl/无策略） | rfl/term | `(φ1 φ2 : ℚ) : freqDiff φ1 φ2 = φ2 - φ1` |
| `RelativeRelation::phase_lock_constant` | 23 | 机械闭合（ring） | ring | `(φ1 φ2 δ : ℚ) (h : φ2 - φ1 = δ) : (φ2 + δ) - (φ1 + δ) = φ2 - φ1` |
| `RelativeRelation::doppler_example` | 29 | 机械闭合（norm_num） | norm_num | `: compose (1/2) (1/2) = 4/5` |
| `RelativeRelation::doppler_shift` | 31 | 重写/引用（rw） | rw | `(k : ℚ) : k * compose (1/2) (1/2) = k * (4/5)` |
| `RelativeRelation::boundary_pairing_example` | 35 | 机械闭合（ring） | ring | `(f : ℕ → ℚ) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) = f 3 - f 0` |

### lean_audit/RelativityGeneral.lean（银级，已对齐（自包含），3 条 theorem）

**人读推导（本文件）：** 速度合成相关代数：(1+t²)²−4t²=(1−t²)²；两倍分子/分母恒等式。

**Mathlib/标准锚点：** ring / nlinarith。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `RelativityGeneral::rel_key` | 13 | 机械闭合（ring） | ring | `(t:ℚ) : (1+t*t)^2 - 4*t*t = (1-t*t)^2` |
| `RelativityGeneral::compose_half_num` | 14 | 机械闭合（ring） | ring | `(t:ℚ) : (t+t)*(1+t*t) = 2*t*(1+t*t)` |
| `RelativityGeneral::half_cut_num` | 15 | 机械闭合（ring） | ring | `(t:ℚ) : t*((1+t*t)+(1-t*t)) = 2*t` |

### lean_audit/RelativityTopology.lean（银级，部分对齐（rfl 重言式需修），2 条 theorem）

**人读推导（本文件）：** 光锥零点：t²−x²=0 ⇔ (t−x)(t+x)=0 ⇔ t=±x（真推导）。但名为 lightcone_lorentz_invariant 的定理只是 s2 t x = s2 t x（rfl），没做 boost；真正的 boost 证明在 MutualReference7/MountInvariant。

**Mathlib/标准锚点：** nlinarith；mul_eq_zero；ring；真实 boost 锚点见 MutualReference7。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `RelativityTopology::lightcone_lorentz_invariant` | 17 | 定义重言（rfl/无策略） | rfl/term | `(t x : ℚ) : s2 t x = s2 t x` |
| `RelativityTopology::lightcone_zero_iff` | 20 | 结构化推导（have+rcases） | ring, nlinarith, linarith, unfold, have, constructor, intro, rcases, subst, left, right | `(t x : ℚ) : s2 t x = 0 ↔ (t = x ∨ t = -x)` |

### lean_audit/SBPart.lean（银级，已对齐（自包含），1 条 theorem）

**人读推导（本文件）：** 分部求和：对 n 归纳。sb f g 0=0，sb2 f g 0=0，右边 f0 g0−f0 g0−0=0。n+1 时 sb=sb(n)+f n(g(n+1)−g n)；用归纳假设替换 sb(n)，展开 sb2(n+1)=sb2(n)+g(n+1)(f(n+1)−f n)，整理各项得 f(n+1)g(n+1)−f0g0−sb2(n+1)。

**Mathlib/标准锚点：** Nat 归纳（模式匹配 | 0 => / | n+1 =>）；simp only；rw 归纳假设；grind。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `SBPart::sbp` | 20 | 重写/引用（rw+simp+grind） | rw, simp, grind | `(f g : Nat → Int) : ∀ n, sb f g n = f n * g n - f 0 * g 0 - sb2 f g n` |

### lean_audit/SRDoppler.lean（银级，已对齐（自包含），2 条 theorem）

**人读推导（本文件）：** k(t)=√((1+t)/(1−t))。k(t)k(−t)=√((1+t)/(1−t)·(1−t)/(1+t))=1；同态交叉相乘恒等式由代数展开。

**Mathlib/标准锚点：** field_simp；ring；有理形式。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `SRDoppler::doppler_recip` | 14 | 机械闭合（field_simp+ring+simp） | simp, ring, field_simp | `(t:ℚ)(h1:1-t≠0)(h2:1+t≠0) : k t * k (-t) = 1` |
| `SRDoppler::doppler_hom_cross` | 16 | 机械闭合（ring） | ring | `(a b:ℚ) : (1+a*b+a+b)*(1-a)*(1-b) = (1+a*b-a-b)*(1+a)*(1+b)` |

### lean_audit/Scratch.lean（铜级，作废（不计入 active 证据），1 条 theorem）

**人读推导（本文件）：** 作废记录：草稿（整数平方非负）。

**Mathlib/标准锚点：** 无有效锚点（作废）

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Scratch::int_sq_nonneg` | 7 | 结构化推导（have） | omega, grind, exact, have | `(x : Int) : 0 ≤ x * x` |

### lean_audit/Telescope.lean（银级，已对齐（自包含），2 条 theorem）

**人读推导（本文件）：** 对 n 归纳：Σ_{i<n+1}(f(i+1)−f(i))=[Σ_{i<n}…]+(f(n+1)−f(n))=(f(n)−f(0))+(f(n+1)−f(n))=f(n+1)−f(0)；闭链 f(n)=f(0) 时和 0。

**Mathlib/标准锚点：** List.range_succ；List.foldl_append；rw 归纳假设；simp。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `Telescope::tele` | 13 | 重写/引用（rw+simp+omega） | rw, simp, omega | `(f : Nat → Int) : ∀ n : Nat, (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 = f n - f 0` |
| `Telescope::tele_closed` | 20 | 重写/引用（rw+omega） | rw, omega | `(f : Nat → Int) (n : Nat) : (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 + (f 0 - f n) = 0` |

### lean_audit/V2_ReDerivation.lean（银级，已对齐（v2 重推·定义展开），9 条 theorem）

**人读推导（本文件）：** 设读数 P(p)=(p1+p2)/2、相对差 D(p)=p2−p1。完全分解：把 P、D 代入 L(a,d)=(a−d/2,a+d/2)，逐分量求平均/求差即回原值；反方向同理。只取读数不可逆：P(1,3)=P(2,2)=2 而两点不同；若存在 f 由读数恢复原点，则 f(2) 同时等于 (1,3) 与 (2,2)，矛盾。等分求和：m 个 x/m 相加得 x（m≠0）。E_n=θ0/2^(n+1)：E_{n+1}=E_n/2，且 E_n−E_{n+1}=E_{n+1}。

**Mathlib/标准锚点：** 定义展开 + ring / field_simp / norm_num；标准对象为 ℚ² 线性分解与列表求和。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `V2_ReDerivation::P_L` | 28 | 重写/引用（ring+unfold） | ring, unfold | `(a d : ℚ) : P (L a d) = a` |
| `V2_ReDerivation::D_L` | 31 | 重写/引用（ring+unfold） | ring, unfold | `(a d : ℚ) : D (L a d) = d` |
| `V2_ReDerivation::L_PD` | 34 | 重写/引用（simp+ring+ext） | simp, ring, ext | `(p : ℚ × ℚ) : L (P p) (D p) = p` |
| `V2_ReDerivation::P_not_injective` | 37 | 机械闭合（constructor+norm_num） | norm_num, constructor | `: P (1, 3) = P (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2)` |
| `V2_ReDerivation::P_cannot_recover` | 41 | 结构化推导（calc+have） | rw, norm_num, have, calc | `: ¬ ∃ f : ℚ → ℚ × ℚ, ∀ p, f (P p) = p` |
| `V2_ReDerivation::sum_diag` | 55 | 机械闭合（field_simp+simp） | simp, field_simp | `(x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x` |
| `V2_ReDerivation::cut_lossless` | 60 | 定义重言（rfl/无策略） | rfl/term | `(x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x` |
| `V2_ReDerivation::E_succ` | 65 | 重写/引用（rw+ring+unfold） | rw, ring, unfold | `(θ0 : ℚ) (n : ℕ) : E θ0 (n + 1) = E θ0 n / 2` |
| `V2_ReDerivation::E_diff` | 70 | 重写/引用（rw+ring） | rw, ring | `(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n + 1) = E θ0 (n + 1)` |

### lean_audit/V3_IntermediateLinks.lean（银级，已对齐（v3 中间环节·Lean 已证），7 条 theorem）

**人读推导（本文件）：** ① P(x,y)=((x+y)/2,(x+y)/2)：P∘P=P；r=x−Px 与 Px 的内积=(x−y)(x+y)/4+(y−x)(x+y)/4=0；故 ‖x‖²=‖Px‖²+‖r‖²。② Q(x,y)=(x+2y,0)：Q²=Q；取 x=(0,1)，Qx=(2,0)，‖Qx‖²=4>1=‖x‖²，且 <x−Qx,Qx>=<(−2,1),(2,0)>=−4≠0，所以 Q 非正交。③ 对任意加群上 P，P x+(x−P x)=x（阿贝尔群恒等）。这就是正交切无损/斜切有损的 Lean 内核；它不声称任意投影都无损。

**Mathlib/标准锚点：** V3_IntermediateLinks.lean：diagProj_idem / diagProj_orthogonal / pythagoras_diag / skewProj_idem / skewProj_not_orthogonal / skewProj_expands_norm2 / idem_add_decomp；Lean 4.36.0 exit 0。外部锚点：Hilbert 空间投影定理（Rudin Ch.12；Halmos）；斜幂等投影范数>1 的标准结论。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `V3_IntermediateLinks::diagProj_idem` | 35 | 重写/引用（simp+ext） | simp, ext | `(x : ℚ × ℚ) : diagProj (diagProj x) = diagProj x` |
| `V3_IntermediateLinks::diagProj_orthogonal` | 38 | 机械闭合（ring+simp） | simp, ring | `(x : ℚ × ℚ) : dot (x - diagProj x) (diagProj x) = 0` |
| `V3_IntermediateLinks::pythagoras_diag` | 43 | 机械闭合（ring+simp） | simp, ring | `(x : ℚ × ℚ) : norm2 x = norm2 (diagProj x) + norm2 (x - diagProj x)` |
| `V3_IntermediateLinks::skewProj_idem` | 51 | 重写/引用（simp+ext） | simp, ext | `(x : ℚ × ℚ) : skewProj (skewProj x) = skewProj x` |
| `V3_IntermediateLinks::skewProj_not_orthogonal` | 54 | 机械闭合（norm_num） | norm_num | `: dot (((0, 1) : ℚ × ℚ) - skewProj (0, 1)) (skewProj (0, 1)) ≠ 0` |
| `V3_IntermediateLinks::skewProj_expands_norm2` | 58 | 机械闭合（constructor+norm_num） | norm_num, constructor | `: norm2 (skewProj (0, 1)) = 4 ∧ norm2 (((0, 1) : ℚ × ℚ)) = 1` |
| `V3_IntermediateLinks::idem_add_decomp` | 63 | 定义重言（rfl/无策略） | rfl/term | `{V : Type*} [AddCommGroup V] (P : V → V) (x : V) : P x + (x - P x) = x` |

### lean_audit/V4_RelativeFrequency.lean（银级，已对齐（v4 相对频率·Lean 已证），8 条 theorem）

**人读推导（本文件）：** 相对频率差 relDiff w1 w2=w1−w2 在整体平移 (g,g) 下不变；relDiff=0⇔w1=w2；相位差 (w1t+p1)−(w2t+p2)=relDiff·t+(p1−p2)，同频时恒为 p1−p2（无漂移）。1+1 维 boost：ω'=cosh u·ω−sinh u·k，k'=−sinh u·ω+cosh u·k；平方差 =(cosh²u−sinh²u)(ω²−k²)=ω²−k²。光速 k=ω 时 ω'=ω(cosh u−sinh u)=ω·e^{−u}；这就是 Doppler 因子。整体频率平移是规范，相对差是唯一可读量。

**Mathlib/标准锚点：** V4_RelativeFrequency.lean：relDiff_shift_invariant / relDiff_zero_iff / phase_diff_drift / same_freq_no_drift / wave_boost_preserves_dispersion / lightlike_doppler / lightlike_doppler_exp / gauge_invariant_is_relDiff；Lean 4.36.0 exit 0。外部锚点：Einstein 1905 §7 Doppler；Landau–Lifshitz《The Classical Theory of Fields》§7；四维波矢 k=(ω/c,k) 的 Lorentz 变换。

| theorem | 行 | Lean 形态 | 策略 | 结论（陈述原文截断） |
|---|---:|---|---|---|
| `V4_RelativeFrequency::relDiff_shift_invariant` | 26 | 重写/引用（ring+unfold） | ring, unfold | `(g w1 w2 : ℝ) : relDiff (w1 + g) (w2 + g) = relDiff w1 w2` |
| `V4_RelativeFrequency::relDiff_zero_iff` | 30 | 重写/引用（linarith+unfold+constructor+intro） | linarith, unfold, constructor, intro | `(w1 w2 : ℝ) : relDiff w1 w2 = 0 ↔ w1 = w2` |
| `V4_RelativeFrequency::phase_diff_drift` | 34 | 重写/引用（ring+unfold） | ring, unfold | `(w1 w2 p1 p2 t : ℝ) : (w1 * t + p1) - (w2 * t + p2) = relDiff w1 w2 * t + (p1 - p2)` |
| `V4_RelativeFrequency::same_freq_no_drift` | 38 | 机械闭合（intro+ring） | ring, intro | `(w p1 p2 : ℝ) : ∀ t : ℝ, (w * t + p1) - (w * t + p2) = p1 - p2` |
| `V4_RelativeFrequency::wave_boost_preserves_dispersion` | 47 | 结构化推导（calc） | rw, ring, unfold, calc | `(u w k : ℝ) : (boostW u w k)^2 - (boostK u w k)^2 = w^2 - k^2` |
| `V4_RelativeFrequency::lightlike_doppler` | 56 | 重写/引用（ring+unfold） | ring, unfold | `(u w : ℝ) : boostW u w w = w * (Real.cosh u - Real.sinh u)` |
| `V4_RelativeFrequency::lightlike_doppler_exp` | 61 | 结构化推导（calc） | rw, ring, unfold, calc | `(u w : ℝ) : boostW u w w = w * Real.exp (-u)` |
| `V4_RelativeFrequency::gauge_invariant_is_relDiff` | 68 | 重写/引用（ring+unfold） | ring, unfold | `(g w1 w2 : ℝ) : (w1 + g) - (w2 + g) = relDiff w1 w2` |

## 未闭合的桥（G 清单，v2 状态）

| 编号 | 位置 | 状态（审计判断） | 说明 |
|---|---|---|---|
| G1 | 精度递推=拓扑切分（同一件事） | **未证/开放** | θ/2 与 2^n 计数都是标准事实，但「同一个切」需给出共同结构的同构，仓库未给。 |
| G2 | 相位差→频率差 | **部分对齐** | 相位差对时间求导=ω1−ω2 是标准结论；Lean 只证代数式，未对求导形式化。 |
| G3 | 纠缠=同频 | **未证/开放** | 无耦合振子↔纠缠态的映射；经典相位与量子非局域关联范畴不同。 |
| G4 | 行波=驻波叠加 | **已对齐** | MutualReference4 用 Real.sin_sub 证明。 |
| G5 | telescoping 接 Mathlib | **部分对齐** | D2_Stokes 的 walkSum 是自包含归纳；LandGauss 用了 Finset.sum_range_sub；标准结果都在，同一过程的映射可再细化。 |
| G6 | s² 不变真证 | **已对齐** | MutualReference7 用 cosh²−sinh²=1 证明；MountInvariant 给出有理参数版。 |
| G7 | 三侧面完全同构 | **未证/开放** | 只有若干两两标准对应（相对论↔双曲几何、QM 范数↔四元数），无三边同构定理。 |
| G8 | 连续=离散涌现（4 由 3 生） | **未证/开放** | 「涌现」未定义为标准数学对象，无形式化。 |

## 使用方式

- 论文/README 只把「已对齐」条目标为标准结果；
- 「部分对齐/需补人读细化」只作练习或待办；
- 「作废」只留历史，不作证据。

