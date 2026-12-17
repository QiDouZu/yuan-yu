# 全部 theorem 逐条台账

> 由 `tools/build_ledger.py` 自动生成；`statement` 为去掉名字后的绑定与类型文本。

## `Adjoint::adjoint`（银级 · active）
- 位置：`lean_audit/Adjoint.lean:15`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : Int → Int) : pairC0 boundary f = cob f`
- 策略：simp, omega

## `Adjoint::pair_add`（银级 · active）
- 位置：`lean_audit/Adjoint.lean:17`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(c f g : Int → Int) : pairC0 c (fun x => f x + g x) = pairC0 c f + pairC0 c g`
- 策略：rw, simp, omega

## `Adjoint::pair_neg`（银级 · active）
- 位置：`lean_audit/Adjoint.lean:19`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(c f : Int → Int) : pairC0 c (fun x => -f x) = -pairC0 c f`
- 策略：rw, simp, omega

## `AnchorFixed::anchor_norm_fixed`（银级 · active）
- 位置：`lean_audit/AnchorFixed.lean:13`
- 形态：结构化推导（have）
- 陈述：`(a b c s:ℚ)(h:c*c+s*s=1)(hab:a*a+b*b=1) : (c*a-s*b)^2+(s*a+c*b)^2=1`
- 策略：rw, ring, have

## `AnchorFixed::anchor_diff_fixed`（银级 · active）
- 位置：`lean_audit/AnchorFixed.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(a c:ℚ) : (a+c)-(a+c)=0`
- 策略：ring

## `AxesReference::proj_idempotent`（银级 · active）
- 位置：`lean_audit/AxesReference.lean:19`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(y : List ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift (collapse y) m) = collapse y`
- 策略：simp, field_simp

## `AxesReference::invariant_under_axes`（银级 · active）
- 位置：`lean_audit/AxesReference.lean:25`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(x : ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift x m) = x`
- 策略：simp, field_simp

## `AxesReference::loss_sum_zero`（银级 · active）
- 位置：`lean_audit/AxesReference.lean:31`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/8 : ℚ) + (-1/8) = 0`
- 策略：norm_num

## `AxesReference::pythagoras_split`（银级 · active）
- 位置：`lean_audit/AxesReference.lean:34`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2`
- 策略：norm_num

## `Bottom::delta_const`（银级 · active）
- 位置：`lean_audit/Bottom.lean:13`
- 形态：机械闭合（simp）
- 陈述：`(c u v : Int) : delta (fun _ => c) u v = 0`
- 策略：simp

## `Bottom::delta_lin`（银级 · active）
- 位置：`lean_audit/Bottom.lean:16`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f g : Int → Int) (a b u v : Int) : delta (fun x => a * f x + b * g x) u v = a * delta f u v + b * delta g u v`
- 策略：rw, simp, omega

## `Bottom::delta_neg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:21`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : Int → Int) (u v : Int) : delta (fun x => - f x) u v = - delta f u v`
- 策略：simp, omega

## `Bottom::delta_sub`（银级 · active）
- 位置：`lean_audit/Bottom.lean:24`
- 形态：机械闭合（omega+simp）
- 陈述：`(f g : Int → Int) (u v : Int) : delta (fun x => f x - g x) u v = delta f u v - delta g u v`
- 策略：simp, omega

## `Bottom::delta_telescope3`（银级 · active）
- 位置：`lean_audit/Bottom.lean:27`
- 形态：机械闭合（omega）
- 陈述：`(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) = f 3 - f 0`
- 策略：omega

## `Bottom::delta_zero_iff`（银级 · active）
- 位置：`lean_audit/Bottom.lean:30`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : Int → Int) (u v : Int) : delta f u v = 0 ↔ f v = f u`
- 策略：simp, omega

## `Bottom::delta_add`（银级 · active）
- 位置：`lean_audit/Bottom.lean:34`
- 形态：机械闭合（omega+simp）
- 陈述：`(f g : Int → Int) (u v : Int) : delta (fun x => f x + g x) u v = delta f u v + delta g u v`
- 策略：simp, omega

## `Bottom::delta_antisym`（银级 · active）
- 位置：`lean_audit/Bottom.lean:37`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : Int → Int) (u v : Int) : delta f u v = - delta f v u`
- 策略：simp, omega

## `Bottom::delta_telescope4`（银级 · active）
- 位置：`lean_audit/Bottom.lean:40`
- 形态：机械闭合（omega）
- 陈述：`(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 4 - f 3) = f 4 - f 0`
- 策略：omega

## `Bottom::delta_zero_self`（银级 · active）
- 位置：`lean_audit/Bottom.lean:43`
- 形态：机械闭合（simp）
- 陈述：`(f : Int → Int) (u : Int) : delta f u u = 0`
- 策略：simp

## `Bottom::delta_mul`（银级 · active）
- 位置：`lean_audit/Bottom.lean:46`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f g : Int → Int) (u v : Int) : delta (fun x => f x * g x) u v = g v * delta f u v + f u * delta g u v`
- 策略：rw, simp, omega

## `Bottom::delta_cycle3_zero`（银级 · active）
- 位置：`lean_audit/Bottom.lean:53`
- 形态：机械闭合（omega）
- 陈述：`(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 0 - f 2) = 0`
- 策略：omega

## `Bottom::delta_cycle4_zero`（银级 · active）
- 位置：`lean_audit/Bottom.lean:56`
- 形态：机械闭合（omega）
- 陈述：`(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3) = 0`
- 策略：omega

## `Bottom::stokes_additivity`（银级 · active）
- 位置：`lean_audit/Bottom.lean:59`
- 形态：机械闭合（omega）
- 陈述：`(f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3) = ((f 1 - f 0) + (f 3 - f 1) + (f 0 - f 3)) + ((f 2 - f 1) + (f 3 - f 2) + (f 1 - f 3))`
- 策略：omega

## `Bottom::int_sq_nonneg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:64`
- 形态：结构化推导（have）
- 陈述：`(x : Int) : 0 ≤ x * x`
- 策略：omega, grind, exact, have

## `Bottom::dirichlet2_nonneg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:71`
- 形态：结构化推导（have）
- 陈述：`(a b : Int) : 0 ≤ a * a + b * b`
- 策略：omega, have

## `Bottom::dirichlet4_nonneg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:74`
- 形态：结构化推导（have）
- 陈述：`(a b c d : Int) : 0 ≤ a * a + b * b + c * c + d * d`
- 策略：omega, have

## `Bottom::dirichlet_delta2_nonneg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:78`
- 形态：结构化推导（have）
- 陈述：`(f : Int → Int) : 0 ≤ delta f 0 1 * delta f 0 1 + delta f 1 2 * delta f 1 2`
- 策略：omega, have

## `Bottom::dirichlet_weighted2_nonneg`（银级 · active）
- 位置：`lean_audit/Bottom.lean:81`
- 形态：结构化推导（have）
- 陈述：`(f : Int → Int) (c1 c2 : Int) (h1 : 0 ≤ c1) (h2 : 0 ≤ c2) : 0 ≤ c1 * (delta f 0 1 * delta f 0 1) + c2 * (delta f 1 2 * delta f 1 2)`
- 策略：omega, have

## `Bottom::delta_const_add`（银级 · active）
- 位置：`lean_audit/Bottom.lean:87`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : Int → Int) (c : Int) (u v : Int) : delta (fun x => f x + c) u v = delta f u v`
- 策略：simp, omega

## `Bottom::summation_by_parts2`（银级 · active）
- 位置：`lean_audit/Bottom.lean:90`
- 形态：重写/引用（rw+grind）
- 陈述：`(f0 f1 g0 g1 : Int) : f0 * (g1 - g0) = f1 * g1 - f0 * g0 - g1 * (f1 - f0)`
- 策略：rw, grind

## `CellRecursion::wedge_self`（银级 · active）
- 位置：`lean_audit/CellRecursion.lean:14`
- 形态：机械闭合（ring+simp）
- 陈述：`(u:ℚ×ℚ) : wedge u u = 0`
- 策略：simp, ring

## `CellRecursion::wedge_antisym`（银级 · active）
- 位置：`lean_audit/CellRecursion.lean:15`
- 形态：机械闭合（ring+simp）
- 陈述：`(u v:ℚ×ℚ) : wedge u v = -wedge v u`
- 策略：simp, ring

## `CellRecursion::nonparallel_spans`（银级 · active）
- 位置：`lean_audit/CellRecursion.lean:16`
- 形态：机械闭合（norm_num）
- 陈述：`: wedge (1,0) (0,1) = 1`
- 策略：norm_num

## `CellRecursion::parallel_zero`（银级 · active）
- 位置：`lean_audit/CellRecursion.lean:17`
- 形态：机械闭合（norm_num）
- 陈述：`: wedge (1,0) (2,0) = 0`
- 策略：norm_num

## `CellRecursion::d2_triangle`（银级 · active）
- 位置：`lean_audit/CellRecursion.lean:18`
- 形态：机械闭合（norm_num）
- 陈述：`: ((1-0)+(2-1)+(0-2) : Int) = 0`
- 策略：norm_num

## `Coupling::coupling_pi_L`（银级 · active）
- 位置：`lean_audit/Coupling.lean:18`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(x : ℚ) (m : ℕ) (hm : m ≠ 0) : collapse (lift x m) = x`
- 策略：simp, field_simp

## `Coupling::projection_L_pi_ne`（银级 · active）
- 位置：`lean_audit/Coupling.lean:22`
- 形态：机械闭合（norm_num）
- 陈述：`: lift (collapse [1/2, 1/4]) 2 ≠ [1/2, 1/4]`
- 策略：norm_num

## `Coupling::projection_loss_orthogonal`（银级 · active）
- 位置：`lean_audit/Coupling.lean:26`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/2 : ℚ)^2 + (1/4)^2 = (3/8)^2 + (3/8)^2 + (1/8)^2 + (-1/8)^2`
- 策略：norm_num

## `Coupling::projection_loss_sum_zero`（银级 · active）
- 位置：`lean_audit/Coupling.lean:29`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/8 : ℚ) + (-1/8) = 0`
- 策略：norm_num

## `Coupling::relative_diff_shift_invariant`（银级 · active）
- 位置：`lean_audit/Coupling.lean:32`
- 形态：机械闭合（ring）
- 陈述：`(a b g : ℚ) : (b + g) - (a + g) = b - a`
- 策略：ring

## `Coupling::phase_lock_constant_diff`（银级 · active）
- 位置：`lean_audit/Coupling.lean:37`
- 形态：机械闭合（ring）
- 陈述：`(θ₁ θ₂ ω t : ℚ) : (θ₂ + ω * t) - (θ₁ + ω * t) = θ₂ - θ₁`
- 策略：ring

## `Coupling::relative_diff_zero_iff`（银级 · active）
- 位置：`lean_audit/Coupling.lean:42`
- 形态：机械闭合（constructor+intro+linarith）
- 陈述：`(a b : ℚ) : b - a = 0 ↔ a = b`
- 策略：linarith, constructor, intro

## `CouplingLift::proj_not_injective`（银级 · active）
- 位置：`lean_audit/CouplingLift.lean:20`
- 形态：机械闭合（constructor+norm_num）
- 陈述：`: proj (1, 3) = proj (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2)`
- 策略：norm_num, constructor

## `CouplingLift::couple_reconstructs`（银级 · active）
- 位置：`lean_audit/CouplingLift.lean:26`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(a b : ℚ) : lift (proj (a, b)) (rel (a, b)) = (a, b)`
- 策略：ring_nf, unfold

## `CouplingLift::couple_unique`（银级 · active）
- 位置：`lean_audit/CouplingLift.lean:31`
- 形态：重写/引用（ring_nf+unfold+constructor）
- 陈述：`(p d : ℚ) : proj (lift p d) = p ∧ rel (lift p d) = d`
- 策略：ring_nf, unfold, constructor

## `CouplingLiftN::couple_reconstructs_n3`（银级 · active）
- 位置：`lean_audit/CouplingLiftN.lean:21`
- 形态：机械闭合（ring_nf+simp）
- 陈述：`(a b c : ℚ) : lift3 (proj3 (a, b, c)) (rel3 (a, b, c)).1 (rel3 (a, b, c)).2 = (a, b, c)`
- 策略：simp, ring_nf

## `CouplingLiftN::proj_not_inj_n3`（银级 · active）
- 位置：`lean_audit/CouplingLiftN.lean:27`
- 形态：机械闭合（constructor+norm_num）
- 陈述：`: proj3 (1, 3, 5) = proj3 (3, 3, 3) ∧ ((1, 3, 5) : ℚ × ℚ × ℚ) ≠ (3, 3, 3)`
- 策略：norm_num, constructor

## `CouplingThermo::prob_sum`（银级 · active）
- 位置：`lean_audit/CouplingThermo.lean:12`
- 形态：机械闭合（field_simp）
- 陈述：`(x:ℚ)(h:1+x≠0) : 1/(1+x)+x/(1+x)=1`
- 策略：field_simp

## `CouplingThermo::detailed_balance`（银级 · active）
- 位置：`lean_audit/CouplingThermo.lean:13`
- 形态：机械闭合（ring）
- 陈述：`(x:ℚ)(_h:1+x≠0) : x/(1+x)=x*(1/(1+x))`
- 策略：ring

## `CouplingThermo::m_two`（银级 · active）
- 位置：`lean_audit/CouplingThermo.lean:14`
- 形态：机械闭合（field_simp+ring）
- 陈述：`(x:ℚ)(h:1+x≠0) : 1/(1+x)-x/(1+x)=(1-x)/(1+x)`
- 策略：ring, field_simp

## `CouplingThermo::varC`（银级 · active）
- 位置：`lean_audit/CouplingThermo.lean:15`
- 形态：结构化推导（let）
- 陈述：`(x:ℚ)(h:1+x≠0) : let p0`
- 策略：ring, field_simp, let

## `D10_StokesAdditivity::square_additivity`（银级 · active）
- 位置：`lean_audit/D10_StokesAdditivity.lean:33`
- 形态：结构化推导（have）
- 陈述：`(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a b c d : α) : circ w [a, b, c, d] = circ w [a, b, d] + circ w [b, c, d]`
- 策略：simp, omega, have

## `D10_StokesAdditivity::square_additivity_ac`（银级 · active）
- 位置：`lean_audit/D10_StokesAdditivity.lean:41`
- 形态：结构化推导（have）
- 陈述：`(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a b c d : α) : circ w [a, b, c, d] = circ w [a, b, c] + circ w [a, c, d]`
- 策略：simp, omega, have

## `D10_StokesAdditivity::fan_triangulation`（银级 · active）
- 位置：`lean_audit/D10_StokesAdditivity.lean:55`
- 形态：结构化推导（have）
- 陈述：`(w : α → α → Int) (hanti : ∀ a b : α, w b a = - w a b) (a : α) : ∀ vs : List α, circ w (a :: vs) = fan w a vs | [] => by simp [circ, loop, fan] have h`
- 策略：rw, simp, omega, have

## `D10_StokesAdditivity::loop_delta`（银级 · active）
- 位置：`lean_audit/D10_StokesAdditivity.lean:74`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : α → Int) (first prev : α) : ∀ rest : List α,`
- 策略：simp, omega

## `D10_StokesAdditivity::circ_delta_zero`（银级 · active）
- 位置：`lean_audit/D10_StokesAdditivity.lean:82`
- 形态：机械闭合（simp）
- 陈述：`(f : α → Int) : ∀ l : List α,`
- 策略：simp

## `D2_Stokes::walkSum_eq`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:26`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f : α → Int) (v : Nat → α) : ∀ m : Nat,`
- 策略：rw, simp, omega

## `D2_Stokes::closed_walk_stokes`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:34`
- 形态：重写/引用（rw+omega）
- 陈述：`(f : α → Int) (v : Nat → α) (m : Nat) (hv : v m = v 0) : walkSum f v m = 0`
- 策略：rw, omega

## `D2_Stokes::walk_stokes`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:40`
- 形态：定义重言（rfl/无策略）
- 陈述：`(f : α → Int) (v : Nat → α) (m : Nat) : walkSum f v m = f (v m) - f (v 0)`
- 策略：rfl/term

## `D2_Stokes::sum_map_eq_of_perm`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:56`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f : α → Int) : ∀ {l₁ l₂ : List α}, l₁.Perm l₂ →`
- 策略：rw, simp, omega

## `D2_Stokes::edgeSum_delta_eq`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:68`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f : α → Int) : ∀ es : List (α × α),`
- 策略：rw, simp, omega

## `D2_Stokes::closed_chain_stokes`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:79`
- 形态：结构化推导（have）
- 陈述：`(f : α → Int) (es : List (α × α)) (h : Closed es) : edgeSum (fun e => delta f e) es = 0`
- 策略：rw, simp, omega, have

## `D2_Stokes::closed_chain_stokes_fin`（银级 · active）
- 位置：`lean_audit/D2_Stokes.lean:87`
- 形态：定义重言（rfl/无策略）
- 陈述：`(n : Nat) (f : Fin n → Int) (es : List (Fin n × Fin n)) (h : Closed es) : edgeSum (fun e => delta f e) es = 0`
- 策略：rfl/term

## `D7_CurlFree::curl_delta_zero`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:28`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : α → Int) (a b c : α) : curl (fun u v => delta f u v) a b c = 0`
- 策略：simp, omega

## `D7_CurlFree::curl_triangle_alt`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:34`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : α → Int) (a b c : α) : delta f a b + delta f b c - delta f a c = 0`
- 策略：simp, omega

## `D7_CurlFree::curl_degenerate_delta`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:39`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : α → Int) (a b : α) : delta f a b + delta f b a = 0`
- 策略：simp, omega

## `D7_CurlFree::curl_delta_zero_fin`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:44`
- 形态：定义重言（rfl/无策略）
- 陈述：`(n : Nat) (f : Fin n → Int) (a b c : Fin n) : curl (fun u v => delta f u v) a b c = 0`
- 策略：rfl/term

## `D7_CurlFree::curl_add`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:48`
- 形态：机械闭合（omega+simp）
- 陈述：`(w₁ w₂ : α → α → Int) (a b c : α) : curl (fun u v => w₁ u v + w₂ u v) a b c = curl w₁ a b c + curl w₂ a b c`
- 策略：simp, omega

## `D7_CurlFree::curl_neg`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:53`
- 形态：机械闭合（omega+simp）
- 陈述：`(w : α → α → Int) (a b c : α) : curl (fun u v => - w u v) a b c = - curl w a b c`
- 策略：simp, omega

## `D7_CurlFree::square_delta_zero`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:58`
- 形态：机械闭合（omega+simp）
- 陈述：`(f : α → Int) (a b c d : α) : delta f a b + delta f b c + delta f c d + delta f d a = 0`
- 策略：simp, omega

## `D7_CurlFree::exact_is_curl_free`（银级 · active）
- 位置：`lean_audit/D7_CurlFree.lean:64`
- 形态：定义重言（rfl/无策略）
- 陈述：`(f : α → Int) : ∀ a b c : α, curl (fun u v => delta f u v) a b c = 0`
- 策略：rfl/term

## `D9_TreeCohomology::pot_root`（银级 · active）
- 位置：`lean_audit/D9_TreeCohomology.lean:31`
- 形态：重写/引用（rw+simp）
- 陈述：`(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) : pot root parent rank hdec w root = 0`
- 策略：rw, simp

## `D9_TreeCohomology::pot_delta`（银级 · active）
- 位置：`lean_audit/D9_TreeCohomology.lean:38`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : pot root parent rank hdec w v - pot root parent rank hdec w (parent v) = w v`
- 策略：rw, simp, omega

## `D9_TreeCohomology::pot_is_delta`（银级 · active）
- 位置：`lean_audit/D9_TreeCohomology.lean:49`
- 形态：机械闭合（exact+simp）
- 陈述：`(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : delta (pot root parent rank hdec w) (parent v) v = w v`
- 策略：simp, exact

## `D9_TreeCohomology::tree_cochain_exact`（银级 · active）
- 位置：`lean_audit/D9_TreeCohomology.lean:57`
- 形态：结构化推导（refine）
- 陈述：`(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) : ∃ f : α → Int, ∀ v : α, v ≠ root → f v - f (parent v) = w v`
- 策略：exact, refine, intro

## `D9_TreeCohomology::pot_step`（银级 · active）
- 位置：`lean_audit/D9_TreeCohomology.lean:66`
- 形态：重写/引用（rw+simp）
- 陈述：`(root : α) (parent : α → α) (rank : α → Nat) (hdec : ∀ v : α, v ≠ root → rank (parent v) < rank v) (w : α → Int) (v : α) (hv : v ≠ root) : pot root parent rank hdec w v = w v + pot root parent rank hdec w (parent v)`
- 策略：rw, simp

## `DimBias::leak_gt_overshoot`（银级 · active）
- 位置：`lean_audit/DimBias.lean:18`
- 形态：结构化推导（have）
- 陈述：`(θ0 : ℚ) (n : ℕ) (hθ : θ0 > 0) : E θ0 n > E θ0 (n+1)`
- 策略：rw, ring_nf, nlinarith, unfold, field_simp, have

## `DimBias::bias_gap_halves`（银级 · active）
- 位置：`lean_audit/DimBias.lean:26`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)`
- 策略：ring_nf, unfold

## `DimBias::bias_gap_converges`（银级 · active）
- 位置：`lean_audit/DimBias.lean:31`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = θ0 / (2^(n+2) : ℚ)`
- 策略：ring_nf, unfold

## `EigenRegen::var_regen`（银级 · active）
- 位置：`lean_audit/EigenRegen.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(a b : ℚ) : ((a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2) / 2 = (a ^ 2 + b ^ 2) / 2 - ((a + b) / 2) ^ 2`
- 策略：ring

## `EigenRegen::mean_regen`（银级 · active）
- 位置：`lean_audit/EigenRegen.lean:22`
- 形态：定义重言（rfl/无策略）
- 陈述：`(a b : ℚ) : (a + b) / 2 = (a + b) / 2`
- 策略：rfl/term

## `EigenRegen::energy_regen`（银级 · active）
- 位置：`lean_audit/EigenRegen.lean:25`
- 形态：机械闭合（norm_num）
- 陈述：`: (0 + 1 + 1 + 3 + 3 + 4 : ℚ) / 2 = 6`
- 策略：norm_num

## `EigenRegen::trace_regen`（银级 · active）
- 位置：`lean_audit/EigenRegen.lean:28`
- 形态：机械闭合（norm_num）
- 陈述：`: (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36`
- 策略：norm_num

## `EigenRegen::newton_power_sum`（银级 · active）
- 位置：`lean_audit/EigenRegen.lean:31`
- 形态：机械闭合（constructor+norm_num）
- 陈述：`: (0 + 1 + 1 + 3 + 3 + 4 : ℚ) = 2 * 6 ∧ (0 + 1 + 1 + 9 + 9 + 16 : ℚ) = 36`
- 策略：norm_num, constructor

## `FiveState::theta_halving_half`（铜级 · deprecated）
- 位置：`lean_audit/FiveState.lean:16`
- 形态：定义重言（rfl/无策略）
- 陈述：`(θ : ℚ) : thetaHalving θ = θ / 2`
- 策略：rfl/term

## `FiveState::phase_diff_is_freq_diff`（铜级 · deprecated）
- 位置：`lean_audit/FiveState.lean:20`
- 形态：定义重言（rfl/无策略）
- 陈述：`(φ1 φ2 : ℚ) : phaseDiff φ1 φ2 = φ2 - φ1`
- 策略：rfl/term

## `FiveState::couple_creates_freq_diff_example`（铜级 · deprecated）
- 位置：`lean_audit/FiveState.lean:23`
- 形态：机械闭合（norm_num）
- 陈述：`: compose (1/2) (1/2) ≠ (1/2)`
- 策略：norm_num

## `FiveState::proj_idempotent`（铜级 · deprecated）
- 位置：`lean_audit/FiveState.lean:28`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(a b : ℚ) : proj (proj a b) (proj a b) = proj a b`
- 策略：ring_nf, unfold

## `FiveState::add_axis`（铜级 · deprecated）
- 位置：`lean_audit/FiveState.lean:34`
- 形态：定义重言（rfl/无策略）
- 陈述：`(n : ℕ) : axesAfterCut n = n + 1`
- 策略：rfl/term

## `FrameLink::rot_norm`（银级 · active）
- 位置：`lean_audit/FrameLink.lean:13`
- 形态：结构化推导（have）
- 陈述：`(a b c s:ℚ)(h:c*c+s*s=1) : (c*a-s*b)^2+(s*a+c*b)^2 = a^2+b^2`
- 策略：rw, ring, have

## `FrameLink::shift_diff`（银级 · active）
- 位置：`lean_audit/FrameLink.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(a b c:ℚ) : (b+c)-(a+c) = b-a`
- 策略：ring

## `FrameLink::boost_s2`（银级 · active）
- 位置：`lean_audit/FrameLink.lean:17`
- 形态：结构化推导（have）
- 陈述：`(t x v g:ℚ)(hg:g*g*(1-v*v)=1) : (g*(t-v*x))^2-(g*(x-v*t))^2 = t^2-x^2`
- 策略：rw, ring, have

## `FrameProjection::proj_sum`（银级 · active）
- 位置：`lean_audit/FrameProjection.lean:14`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(y:List ℚ)(m:ℕ)(hm:m≠0) : (P y m).sum = y.sum`
- 策略：simp, field_simp

## `FrameProjection::proj_idem`（银级 · active）
- 位置：`lean_audit/FrameProjection.lean:16`
- 形态：机械闭合（simp）
- 陈述：`(y:List ℚ)(m:ℕ)(hm:m≠0) : P (P y m) m = P y m`
- 策略：simp

## `GapProof::interval_is_type1_error`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:12`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)`
- 策略：ring_nf, unfold

## `GapProof::phase_eq_freq`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:18`
- 形态：定义重言（rfl/无策略）
- 陈述：`(φ1 φ2 : ℚ) : freqDiff φ1 φ2 = φ2 - φ1`
- 策略：rfl/term

## `GapProof::boundary_conservation`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:22`
- 形态：机械闭合（ring）
- 陈述：`(f : ℚ → ℚ) (a b : ℚ) : (f b - f a) + (f a - f b) = 0`
- 策略：ring

## `GapProof::frame_invariant`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:25`
- 形态：机械闭合（ring+subst）
- 陈述：`(I g x : ℚ) (h : g = 1) : I * (g * x) = I * x`
- 策略：ring, subst

## `GapProof::precision_recur`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:28`
- 形态：机械闭合（ring）
- 陈述：`(θ : ℚ) : θ / 2 = θ - θ / 2`
- 策略：ring

## `GapProof::compose_half`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:30`
- 形态：机械闭合（ring）
- 陈述：`(t : ℚ) : (t + t) / (1 + t*t) = 2*t/(1+t*t)`
- 策略：ring

## `GapProof::pi_idem`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:33`
- 形态：定义重言（rfl/无策略）
- 陈述：`(y : ℚ) : p2 (p2 y) = p2 y`
- 策略：rfl/term

## `GapProof::delta_grad`（铜级 · deprecated）
- 位置：`lean_audit/GapProof.lean:35`
- 形态：定义重言（rfl/无策略）
- 陈述：`(f : ℚ → ℚ) (a b : ℚ) : f b - f a = f b - f a`
- 策略：rfl/term

## `Gate::fail_not_admitted`（银级 · active）
- 位置：`lean_audit/Gate.lean:20`
- 形态：定义重言（rfl/无策略）
- 陈述：`: admits .fail = false`
- 策略：rfl/term

## `Gate::pass_admits`（银级 · active）
- 位置：`lean_audit/Gate.lean:21`
- 形态：定义重言（rfl/无策略）
- 陈述：`: admits .pass = true`
- 策略：rfl/term

## `Gate::certified_has_proof`（银级 · active）
- 位置：`lean_audit/Gate.lean:29`
- 形态：定义重言（rfl/无策略）
- 陈述：`{p : Prop} (c : Certified p) : p`
- 策略：rfl/term

## `Gate::unverified_not_adoptable`（银级 · active）
- 位置：`lean_audit/Gate.lean:33`
- 形态：定义重言（rfl/无策略）
- 陈述：`: adoptable false = false`
- 策略：rfl/term

## `Gate::fail_is_blocked`（银级 · active）
- 位置：`lean_audit/Gate.lean:36`
- 形态：重写/引用（rw）
- 陈述：`(c : Certified (0 = 1)) : admits c.verdict = true`
- 策略：rw

## `IntervalArith::width_halving`（银级 · active）
- 位置：`lean_audit/IntervalArith.lean:19`
- 形态：重写/引用（ring+unfold）
- 陈述：`(a b : ℚ) : width (a/2) (b/2) = width a b / 2`
- 策略：ring, unfold

## `IntervalArith::width_halves_to_zero`（银级 · active）
- 位置：`lean_audit/IntervalArith.lean:23`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(a b : ℚ) (n : ℕ) : width (a / (2^n : ℚ)) (b / (2^n : ℚ)) = (b - a) / (2^n : ℚ)`
- 策略：ring_nf, unfold

## `IntervalArith::width_add`（银级 · active）
- 位置：`lean_audit/IntervalArith.lean:28`
- 形态：重写/引用（ring+unfold）
- 陈述：`(a b c d : ℚ) : width (a + c) (b + d) = width a b + width c d`
- 策略：ring, unfold

## `IntervalArith::bracket_contains`（银级 · active）
- 位置：`lean_audit/IntervalArith.lean:33`
- 形态：定义重言（rfl/无策略）
- 陈述：`(lo x hi : ℚ) (h1 : lo ≤ x) (h2 : x ≤ hi) : lo ≤ x ∧ x ≤ hi`
- 策略：rfl/term

## `IntervalArith::loss_sum_zero`（银级 · active）
- 位置：`lean_audit/IntervalArith.lean:37`
- 形态：机械闭合（ring）
- 陈述：`(y1 y2 : ℚ) : let m`
- 策略：ring

## `LandGauss::sum_divg_eq_boundary`（金级 · active）
- 位置：`lean_audit/LandGauss.lean:80`
- 形态：结构化推导（have+refine）
- 陈述：`(F : (Fin d → ℕ) → ℤ) : (∑ x : Cell d N, divg F x) = @boundary d N F`
- 策略：rw, unfold, exact, refine, have, intro

## `LandHJ::dSdt_eq_neg_p_sq`（银级 · active）
- 位置：`lean_audit/LandHJ.lean:31`
- 形态：重写/引用（unfold+field_simp）
- 陈述：`(m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) : dSdt m q q0 t = -((p m q q0 t)^2 / (2 * m))`
- 策略：unfold, field_simp

## `LandHJ::hj_free`（银级 · active）
- 位置：`lean_audit/LandHJ.lean:37`
- 形态：重写/引用（rw+ring+unfold）
- 陈述：`(m q q0 t : ℚ) (ht : t ≠ 0) (hm : m ≠ 0) : dSdt m q q0 t + H m (p m q q0 t) = 0`
- 策略：rw, ring, unfold

## `LandHJ::hj_free_numeric`（银级 · active）
- 位置：`lean_audit/LandHJ.lean:44`
- 形态：重写/引用（norm_num+unfold）
- 陈述：`: dSdt 2 5 1 3 + H 2 (p 2 5 1 3) = 0 ∧ p 2 5 1 3 = 8/3 ∧ S 2 5 1 3 = 16/3 ∧ dSdt 2 5 1 3 = -(16/9)`
- 策略：norm_num, unfold

## `LandHeisenberg::lagrange_two`（金级 · active）
- 位置：`lean_audit/LandHeisenberg.lean:22`
- 形态：机械闭合（ring）
- 陈述：`(a1 a2 b1 b2 : ℚ) : (a1^2 + a2^2) * (b1^2 + b2^2) - (a1 * b1 + a2 * b2)^2 = (a1 * b2 - a2 * b1)^2`
- 策略：ring

## `LandHeisenberg::lagrange_sum_sq`（金级 · active）
- 位置：`lean_audit/LandHeisenberg.lean:27`
- 形态：结构化推导（have+refine）
- 陈述：`(n : ℕ) (a b : Fin n → ℚ) : ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2 = 2 * ((∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2)`
- 策略：rw, simp, ring, apply, refine, have, intro

## `LandHeisenberg::lagrange_identity`（金级 · active）
- 位置：`lean_audit/LandHeisenberg.lean:59`
- 形态：重写/引用（rw+ring）
- 陈述：`(n : ℕ) (a b : Fin n → ℚ) : (∑ i, (a i)^2) * (∑ i, (b i)^2) - (∑ i, a i * b i)^2 = (1/2 : ℚ) * ∑ i : Fin n, ∑ j : Fin n, (a i * b j - a j * b i)^2`
- 策略：rw, ring

## `LandHeisenberg::cauchy_schwarz`（金级 · active）
- 位置：`lean_audit/LandHeisenberg.lean:66`
- 形态：结构化推导（have）
- 陈述：`(n : ℕ) (a b : Fin n → ℚ) : (∑ i, a i * b i)^2 ≤ (∑ i, (a i)^2) * (∑ i, (b i)^2)`
- 策略：norm_num, linarith, exact, apply, have

## `LandNoether::poisson_Q_H_zero`（金级 · active）
- 位置：`lean_audit/LandNoether.lean:40`
- 形态：机械闭合（ring+simp）
- 陈述：`(ω : ℚ) : PB Q (H ω) = 0`
- 策略：simp, ring

## `LeJEPA::linear_identifiability_idempotent`（铜级 · deprecated）
- 位置：`lean_audit/LeJEPA.lean:15`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(y : ℚ × ℚ) : meanProj (meanProj y) = meanProj y`
- 策略：ring_nf, unfold

## `LeJEPA::loss_halves`（铜级 · deprecated）
- 位置：`lean_audit/LeJEPA.lean:20`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 (n+1) = E θ0 n / 2`
- 策略：ring_nf, unfold

## `LeJEPA::loss_converges`（铜级 · deprecated）
- 位置：`lean_audit/LeJEPA.lean:22`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n+1) = E θ0 (n+1)`
- 策略：ring_nf, unfold

## `LeJEPA::cut_creates_freq_diff`（铜级 · deprecated）
- 位置：`lean_audit/LeJEPA.lean:27`
- 形态：机械闭合（norm_num）
- 陈述：`: compose (1/2) (1/2) ≠ (1/2)`
- 策略：norm_num

## `MountInvariant::s2_boost_invariant`（银级 · active）
- 位置：`lean_audit/MountInvariant.lean:19`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(g v t x : ℚ) : let b`
- 策略：ring_nf, unfold

## `MountInvariant::lightcone_boost_fixed`（银级 · active）
- 位置：`lean_audit/MountInvariant.lean:26`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(g v : ℚ) : let b`
- 策略：ring_nf, unfold

## `MountInvariant::proj2_idempotent`（银级 · active）
- 位置：`lean_audit/MountInvariant.lean:34`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(y : ℚ × ℚ) : proj2 (proj2 y) = proj2 y`
- 策略：ring_nf, unfold

## `MutualReference::tanh_add_real`（核心互指 · active）
- 位置：`lean_audit/MutualReference.lean:27`
- 形态：结构化推导（have）
- 陈述：`(u v : ℝ) : Real.tanh (u + v) = (Real.tanh u + Real.tanh v) / (1 + Real.tanh u * Real.tanh v)`
- 策略：rw, field_simp, have

## `MutualReference::compose_tanh`（核心互指 · active）
- 位置：`lean_audit/MutualReference.lean:41`
- 形态：重写/引用（rw+unfold）
- 陈述：`(u v : ℝ) : compose (Real.tanh u) (Real.tanh v) = Real.tanh (u + v)`
- 策略：rw, unfold

## `MutualReference::rapidity_additive`（核心互指 · active）
- 位置：`lean_audit/MutualReference.lean:47`
- 形态：重写/引用（rw）
- 陈述：`(u v : ℝ) : Real.artanh (compose (Real.tanh u) (Real.tanh v)) = u + v`
- 策略：rw

## `MutualReference::doppler_hom`（核心互指 · active）
- 位置：`lean_audit/MutualReference.lean:59`
- 形态：结构化推导（have）
- 陈述：`(t s : ℝ) (ht : t ∈ Set.Ioo (-1) 1) (hs : s ∈ Set.Ioo (-1) 1) : doppler (compose t s) = doppler t * doppler s`
- 策略：rw, unfold, exact, have

## `MutualReference::born_norm_mul`（核心互指 · active）
- 位置：`lean_audit/MutualReference.lean:76`
- 形态：机械闭合（exact）
- 陈述：`(a b : Quaternion ℚ) : Quaternion.normSq (a * b) = Quaternion.normSq a * Quaternion.normSq b`
- 策略：exact

## `MutualReference10::same_frequency_phase_lock`（核心互指 · active）
- 位置：`lean_audit/MutualReference10.lean:26`
- 形态：机械闭合（intro+ring）
- 陈述：`(ω φ₁ φ₂ : ℝ) : ∀ t : ℝ, (ω * t + φ₁) - (ω * t + φ₂) = φ₁ - φ₂`
- 策略：ring, intro

## `MutualReference10::phase_drift_reaches_pi`（核心互指 · active）
- 位置：`lean_audit/MutualReference10.lean:34`
- 形态：结构化推导（have+refine）
- 陈述：`(ω₁ ω₂ φ₁ φ₂ : ℝ) (h : ω₁ ≠ ω₂) : ∃ t : ℝ, (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = π`
- 策略：ring, field_simp, refine, have

## `MutualReference10::phase_pi_is_opposite`（核心互指 · active）
- 位置：`lean_audit/MutualReference10.lean:42`
- 形态：重写/引用（rw）
- 陈述：`(t : ℝ) : Real.cos (t + Real.pi) = - Real.cos t`
- 策略：rw

## `MutualReference10::freq_mismatch_drifts`（核心互指 · active）
- 位置：`lean_audit/MutualReference10.lean:48`
- 形态：机械闭合（ring）
- 陈述：`(ω₁ ω₂ φ₁ φ₂ t : ℝ) : (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = (ω₁ - ω₂) * t + (φ₁ - φ₂)`
- 策略：ring

## `MutualReference11::projection_loss_sum`（核心互指 · active）
- 位置：`lean_audit/MutualReference11.lean:23`
- 形态：结构化推导（have）
- 陈述：`(N : ℕ) : (∑ n ∈ Finset.range N, ((1 / 2 : ℚ) ^ (n + 1))) = 1 - (1 / 2 : ℚ) ^ N`
- 策略：rw, ring, norm_num, field_simp, apply, have, intro, show

## `MutualReference11::projection_loss_halves`（核心互指 · active）
- 位置：`lean_audit/MutualReference11.lean:37`
- 形态：机械闭合（field_simp+ring）
- 陈述：`(θ0 : ℚ) (n : ℕ) : (θ0 / (2 : ℚ) ^ (n + 2)) = (θ0 / (2 : ℚ) ^ (n + 1)) / 2`
- 策略：ring, field_simp

## `MutualReference11::bell_entropy_ln_two`（核心互指 · active）
- 位置：`lean_audit/MutualReference11.lean:43`
- 形态：结构化推导（have）
- 陈述：`: -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2)) = Real.log 2`
- 策略：rw, ring, norm_num, have

## `MutualReference11::projection_loss_equals_entropy`（核心互指 · active）
- 位置：`lean_audit/MutualReference11.lean:55`
- 形态：重写/引用（rw+ring+norm_num）
- 陈述：`: - Real.log (1 / 2 : ℝ) = Real.log 2`
- 策略：rw, ring, norm_num

## `MutualReference12::unit_quaternion_closed`（银级（补录） · active）
- 位置：`lean_audit/MutualReference12.lean:21`
- 形态：重写/引用（rw+norm_num）
- 陈述：`(a b : Quaternion ℚ) (ha : Quaternion.normSq a = 1) (hb : Quaternion.normSq b = 1) : Quaternion.normSq (a * b) = 1`
- 策略：rw, norm_num

## `MutualReference12::unit_quaternion_conj`（银级（补录） · active）
- 位置：`lean_audit/MutualReference12.lean:29`
- 形态：重写/引用（rw+exact）
- 陈述：`(a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) : Quaternion.normSq (star a) = 1`
- 策略：rw, exact

## `MutualReference12::unit_quaternion_pow`（银级（补录） · active）
- 位置：`lean_audit/MutualReference12.lean:35`
- 形态：重写/引用（rw+norm_num）
- 陈述：`(a : Quaternion ℚ) (ha : Quaternion.normSq a = 1) (n : ℕ) : Quaternion.normSq (a ^ n) = 1`
- 策略：rw, norm_num

## `MutualReference13::kl_lemma`（银级（补录） · active）
- 位置：`lean_audit/MutualReference13.lean:22`
- 形态：结构化推导（calc+have）
- 陈述：`(p q : ℝ) (hp : 0 < p) (hq : 0 < q) : p * Real.log (p / q) ≥ p - q`
- 策略：rw, ring, linarith, field_simp, have, calc

## `MutualReference13::kl_divergence_nonneg_two`（银级（补录） · active）
- 位置：`lean_audit/MutualReference13.lean:40`
- 形态：结构化推导（calc+have）
- 陈述：`(p₁ p₂ q₁ q₂ : ℝ) (hp₁ : 0 < p₁) (hp₂ : 0 < p₂) (hq₁ : 0 < q₁) (hq₂ : 0 < q₂) (hp : p₁ + p₂ = 1) (hq : q₁ + q₂ = 1) : 0 ≤ p₁ * Real.log (p₁ / q₁) + p₂ * Real.log (p₂ / q₂)`
- 策略：rw, ring, linarith, have, calc

## `MutualReference14::kl_pair`（银级（补录） · active）
- 位置：`lean_audit/MutualReference14.lean:21`
- 形态：结构化推导（have）
- 陈述：`(p a b : ℝ) (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) : p * Real.log (p / (a * b)) ≥ p - a * b`
- 策略：rw, ring_nf, ring, linarith, field_simp, exact, have

## `MutualReference14::mutual_information_nonneg_2x2`（银级（补录） · active）
- 位置：`lean_audit/MutualReference14.lean:39`
- 形态：结构化推导（have+let）
- 陈述：`(p11 p12 p21 p22 : ℝ) (h11 : 0 < p11) (h12 : 0 < p12) (h21 : 0 < p21) (h22 : 0 < p22) (hnorm : p11 + p12 + p21 + p22 = 1) : let p1`
- 策略：rw, norm_num, nlinarith, linarith, unfold, have, intro, let

## `MutualReference15::conj_action_preserves_norm`（银级（补录） · active）
- 位置：`lean_audit/MutualReference15.lean:22`
- 形态：重写/引用（rw+ring）
- 陈述：`(q v : Quaternion ℚ) (hq : Quaternion.normSq q = 1) : Quaternion.normSq (q * v * star q) = Quaternion.normSq v`
- 策略：rw, ring

## `MutualReference15::conj_action_on_sphere`（银级（补录） · active）
- 位置：`lean_audit/MutualReference15.lean:33`
- 形态：重写/引用（rw+exact）
- 陈述：`(q v : Quaternion ℚ) (hq : Quaternion.normSq q = 1) (hv : Quaternion.normSq v = 1) : Quaternion.normSq (q * v * star q) = 1`
- 策略：rw, exact

## `MutualReference15::one_conj_action`（银级（补录） · active）
- 位置：`lean_audit/MutualReference15.lean:40`
- 形态：机械闭合（simp）
- 陈述：`(v : Quaternion ℚ) : (1 : Quaternion ℚ) * v * star (1 : Quaternion ℚ) = v`
- 策略：simp

## `MutualReference16::root_of_unity_orthogonality`（银级（补录） · active）
- 位置：`lean_audit/MutualReference16.lean:23`
- 形态：结构化推导（have）
- 陈述：`(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (m : ℕ) (hm : ¬ N ∣ m) : (∑ k ∈ Finset.range N, (ζ ^ m) ^ k) = 0`
- 策略：rw, simp, norm_num, field_simp, exact, have, intro

## `MutualReference16::root_of_unity_diagonal`（银级（补录） · active）
- 位置：`lean_audit/MutualReference16.lean:41`
- 形态：机械闭合（simp）
- 陈述：`(N : ℕ) : (∑ _k ∈ Finset.range N, (1 : ℂ)) = N`
- 策略：simp

## `MutualReference17::root_of_unity_norm_eq_one`（银级（补录） · active）
- 位置：`lean_audit/MutualReference17.lean:22`
- 形态：结构化推导（have）
- 陈述：`(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) : ‖ζ‖ = 1`
- 策略：rw, exact, have

## `MutualReference17::root_of_unity_normSq_eq_one`（银级（补录） · active）
- 位置：`lean_audit/MutualReference17.lean:33`
- 形态：重写/引用（rw+norm_num）
- 陈述：`(ζ : ℂ) (N : ℕ) (hζ : IsPrimitiveRoot ζ N) (hN : N ≠ 0) : Complex.normSq ζ = 1`
- 策略：rw, norm_num

## `MutualReference17::unit_root_scaling_preserves_norm`（银级（补录） · active）
- 位置：`lean_audit/MutualReference17.lean:40`
- 形态：重写/引用（rw+norm_num）
- 陈述：`(ζ x : ℂ) (hζ : ‖ζ‖ = 1) : ‖ζ * x‖ = ‖x‖`
- 策略：rw, norm_num

## `MutualReference18::shift_becomes_phase`（银级（补录） · active）
- 位置：`lean_audit/MutualReference18.lean:22`
- 形态：结构化推导（have）
- 陈述：`(ζ : ℂ) (m n k : ℕ) (hmn : m ≤ n) : ζ ^ (n * k) = ζ ^ (m * k) * ζ ^ ((n - m) * k)`
- 策略：rw, omega, have

## `MutualReference18::conv_scalar_kernel`（银级（补录） · active）
- 位置：`lean_audit/MutualReference18.lean:33`
- 形态：重写/引用（rw）
- 陈述：`(ζ : ℂ) (m l k : ℕ) : ζ ^ (m * k) * ζ ^ (l * k) = ζ ^ ((m + l) * k)`
- 策略：rw

## `MutualReference19::halving_log_duality`（银级（补录） · active）
- 位置：`lean_audit/MutualReference19.lean:22`
- 形态：结构化推导（have）
- 陈述：`(θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) : Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) = (n : ℝ) * Real.log 2`
- 策略：rw, field_simp, have

## `MutualReference19::halving_becomes_log_add`（银级（补录） · active）
- 位置：`lean_audit/MutualReference19.lean:30`
- 形态：结构化推导（have）
- 陈述：`(θ0 : ℝ) (n : ℕ) (hθ0 : θ0 ≠ 0) : Real.log (θ0 / (θ0 / (2 : ℝ) ^ (n + 1))) = Real.log (θ0 / (θ0 / (2 : ℝ) ^ n)) + Real.log 2`
- 策略：rw, ring, norm_num, have

## `MutualReference2::pythagoras_of_orthogonal`（核心互指 · active）
- 位置：`lean_audit/MutualReference2.lean:27`
- 形态：重写/引用（rw+simp）
- 陈述：`{E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (u v : E) (h : inner (𝕜`
- 策略：rw, simp

## `MutualReference2::projection_loss_pythagoras`（核心互指 · active）
- 位置：`lean_audit/MutualReference2.lean:36`
- 形态：结构化推导（have+let）
- 陈述：`{E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E] (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y : E) : ‖y‖ ^ 2 = ‖(K.starProjection y : E)‖ ^ 2 + ‖y - (K.starProjection y : E)‖ ^ 2`
- 策略：have, simpa, let

## `MutualReference2::codiff_is_adjoint_of_diff`（核心互指 · active）
- 位置：`lean_audit/MutualReference2.lean:54`
- 形态：机械闭合（exact）
- 陈述：`{E F : Type*} [NormedAddCommGroup E] [NormedAddCommGroup F] [InnerProductSpace ℝ E] [InnerProductSpace ℝ F] [CompleteSpace E] [CompleteSpace F] (d : E →L[ℝ] F) (x : E) (y : F) : inner (𝕜`
- 策略：exact

## `MutualReference20::collatz_odd_gives_even`（银级（补录） · active）
- 位置：`lean_audit/MutualReference20.lean:22`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0`
- 策略：rw

## `MutualReference20::collatz_even_halves`（银级（补录） · active）
- 位置：`lean_audit/MutualReference20.lean:27`
- 形态：重写/引用（simp+unfold）
- 陈述：`(n : ℕ) (hn : n % 2 = 0) : collatz n = n / 2`
- 策略：simp, unfold

## `MutualReference21::three_n_plus_one_injective`（银级（补录） · active）
- 位置：`lean_audit/MutualReference21.lean:19`
- 形态：机械闭合（omega）
- 陈述：`(n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) : n = m`
- 策略：omega

## `MutualReference21::halving_injective_on_even`（银级（补录） · active）
- 位置：`lean_audit/MutualReference21.lean:24`
- 形态：机械闭合（omega）
- 陈述：`(n m : ℕ) (hn : n % 2 = 0) (hm : m % 2 = 0) (h : n / 2 = m / 2) : n = m`
- 策略：omega

## `MutualReference21::mod_two_not_injective`（银级（补录） · active）
- 位置：`lean_audit/MutualReference21.lean:29`
- 形态：结构化推导（have）
- 陈述：`: ¬ (Function.Injective (fun n : ℕ => n % 2))`
- 策略：norm_num, have, intro

## `MutualReference22::three_is_odd`（银级（补录） · active）
- 位置：`lean_audit/MutualReference22.lean:18`
- 形态：机械闭合（norm_num）
- 陈述：`: 3 % 2 = 1`
- 策略：norm_num

## `MutualReference22::mul_three_preserves_parity`（银级（补录） · active）
- 位置：`lean_audit/MutualReference22.lean:21`
- 形态：重写/引用（rw+omega）
- 陈述：`(n : ℕ) : (3 * n) % 2 = n % 2`
- 策略：rw, omega

## `MutualReference22::odd_times_three_odd`（银级（补录） · active）
- 位置：`lean_audit/MutualReference22.lean:27`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (3 * n) % 2 = 1`
- 策略：rw

## `MutualReference22::add_one_flips_parity`（银级（补录） · active）
- 位置：`lean_audit/MutualReference22.lean:32`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (n + 1) % 2 = 0`
- 策略：omega

## `MutualReference22::odd_to_even_via_three_plus_one`（银级（补录） · active）
- 位置：`lean_audit/MutualReference22.lean:37`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0`
- 策略：omega

## `MutualReference23::odd_two_steps`（银级（补录） · active）
- 位置：`lean_audit/MutualReference23.lean:24`
- 形态：结构化推导（have）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : collatz (collatz n) = (3 * n + 1) / 2`
- 策略：rw, simp, unfold, have

## `MutualReference23::odd_effective_step`（银级（补录） · active）
- 位置：`lean_audit/MutualReference23.lean:36`
- 形态：机械闭合（exact）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : collatz (collatz n) = (3 * n + 1) / 2`
- 策略：exact

## `MutualReference23::even_one_step`（银级（补录） · active）
- 位置：`lean_audit/MutualReference23.lean:41`
- 形态：重写/引用（simp+unfold）
- 陈述：`(n : ℕ) (hn : n % 2 = 0) : collatz n = n / 2`
- 策略：simp, unfold

## `MutualReference24::sqrt_log_half`（银级（补录） · active）
- 位置：`lean_audit/MutualReference24.lean:22`
- 形态：重写/引用（rw+ring）
- 陈述：`(x : ℝ) (hx : 0 < x) : Real.log (Real.sqrt x) = (1 / 2 : ℝ) * Real.log x`
- 策略：rw, ring

## `MutualReference24::sqrt_ratio_log`（银级（补录） · active）
- 位置：`lean_audit/MutualReference24.lean:29`
- 形态：重写/引用（rw+ring）
- 陈述：`(x : ℝ) (hx : 0 < x) : Real.log (Real.sqrt x / x) = - (1 / 2 : ℝ) * Real.log x`
- 策略：rw, ring

## `MutualReference25::halve_is_projection`（银级（补录） · active）
- 位置：`lean_audit/MutualReference25.lean:19`
- 形态：机械闭合（exact）
- 陈述：`(n : ℕ) : n / 2 ≤ n`
- 策略：exact

## `MutualReference25::three_n_plus_one_injective`（银级（补录） · active）
- 位置：`lean_audit/MutualReference25.lean:23`
- 形态：机械闭合（omega）
- 陈述：`(n m : ℕ) (h : 3 * n + 1 = 3 * m + 1) : n = m`
- 策略：omega

## `MutualReference25::halve_not_injective`（银级（补录） · active）
- 位置：`lean_audit/MutualReference25.lean:27`
- 形态：结构化推导（have）
- 陈述：`: ¬ (Function.Injective (fun n : ℕ => n / 2))`
- 策略：norm_num, have, intro

## `MutualReference26::odd_net_shrink`（银级（补录） · active）
- 位置：`lean_audit/MutualReference26.lean:20`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (h1 : 1 < n) : (3 * n + 1) / 4 < n`
- 策略：omega

## `MutualReference26::odd_shrink_after_two_halves`（银级（补录） · active）
- 位置：`lean_audit/MutualReference26.lean:25`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (h1 : 1 < n) (h4 : 4 ∣ 3 * n + 1) : ((3 * n + 1) / 2) / 2 < n`
- 策略：omega

## `MutualReference27::mul_three_keeps_parity`（银级（补录） · active）
- 位置：`lean_audit/MutualReference27.lean:19`
- 形态：重写/引用（rw+norm_num）
- 陈述：`(n : ℕ) : (3 * n) % 2 = n % 2`
- 策略：rw, norm_num

## `MutualReference27::add_one_flips_parity`（银级（补录） · active）
- 位置：`lean_audit/MutualReference27.lean:25`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) : (n + 1) % 2 ≠ n % 2`
- 策略：omega

## `MutualReference27::parity_of_sum`（银级（补录） · active）
- 位置：`lean_audit/MutualReference27.lean:30`
- 形态：重写/引用（rw）
- 陈述：`(n m : ℕ) : (n + m) % 2 = (n % 2 + m % 2) % 2`
- 策略：rw

## `MutualReference28::bottom_step`（银级（补录） · active）
- 位置：`lean_audit/MutualReference28.lean:22`
- 形态：重写/引用（simp+unfold）
- 陈述：`(n k : ℕ) (hn : n % 2 = 1) (h : 3 * n + 1 = 2 ^ k) : collatz n = 2 ^ k`
- 策略：simp, unfold

## `MutualReference29::v2_ge_two_shrinks`（银级（补录） · active）
- 位置：`lean_audit/MutualReference29.lean:19`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (h1 : 1 < n) (h4 : 4 ∣ 3 * n + 1) : (3 * n + 1) / 4 < n`
- 策略：omega

## `MutualReference29::v2_eq_one_grows`（银级（补录） · active）
- 位置：`lean_audit/MutualReference29.lean:24`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) / 2 > n`
- 策略：omega

## `MutualReference3::tanh_half_eq_two_sigmoid_sub_one`（核心互指 · active）
- 位置：`lean_audit/MutualReference3.lean:20`
- 形态：结构化推导（have）
- 陈述：`(x : ℝ) : Real.tanh (x / 2) = 2 * sigmoid x - 1`
- 策略：rw, ring_nf, ring, linarith, field_simp, have, show

## `MutualReference3::order_param_sigmoid`（核心互指 · active）
- 位置：`lean_audit/MutualReference3.lean:39`
- 形态：定义重言（rfl/无策略）
- 陈述：`(β : ℝ) : Real.tanh (β / 2) = 2 * sigmoid β - 1`
- 策略：rfl/term

## `MutualReference30::bottom_successor`（银级（补录） · active）
- 位置：`lean_audit/MutualReference30.lean:20`
- 形态：结构化推导（calc）
- 陈述：`(n k : ℕ) (h : 3 * n + 1 = 2 ^ k) : 3 * (4 * n + 1) + 1 = 2 ^ (k + 2)`
- 策略：rw, ring, norm_num, exact, calc, show

## `MutualReference30::one_is_bottom`（银级（补录） · active）
- 位置：`lean_audit/MutualReference30.lean:30`
- 形态：机械闭合（norm_num）
- 陈述：`: 3 * 1 + 1 = 2 ^ 2`
- 策略：norm_num

## `MutualReference31::mod4_one_gives_div4`（银级（补录） · active）
- 位置：`lean_audit/MutualReference31.lean:10`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (h : n % 4 = 1) : (3 * n + 1) % 4 = 0`
- 策略：omega

## `MutualReference31::mod4_three_gives_v2_one`（银级（补录） · active）
- 位置：`lean_audit/MutualReference31.lean:15`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (h : n % 4 = 3) : (3 * n + 1) % 4 = 2`
- 策略：omega

## `MutualReference32::pow_two_odd_core_is_one`（银级（补录） · active）
- 位置：`lean_audit/MutualReference32.lean:22`
- 形态：结构化推导（cases+have）
- 陈述：`: ∀ k : ℕ, 0 < k → Nat.iterate collatz k (2 ^ k) = 1 | 0, h => by simp at h | k+1, _ => by rw [Function.iterate_succ_apply] have hc : collatz (2 ^ (k + 1)) = 2 ^ k`
- 策略：rw, simp, unfold, decide, exact, have, cases

## `MutualReference33::odd_three_n_plus_one_even`（银级（补录） · active）
- 位置：`lean_audit/MutualReference33.lean:19`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : (3 * n + 1) % 2 = 0`
- 策略：rw

## `MutualReference33::align_parity_mod4`（银级（补录） · active）
- 位置：`lean_audit/MutualReference33.lean:26`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (hn : n % 4 = 1) : ((3 * n + 1) / 2) % 2 = 0`
- 策略：omega

## `MutualReference33::align_parity_mod4_odd`（银级（补录） · active）
- 位置：`lean_audit/MutualReference33.lean:30`
- 形态：机械闭合（omega）
- 陈述：`(n : ℕ) (hn : n % 4 = 3) : ((3 * n + 1) / 2) % 2 = 1`
- 策略：omega

## `MutualReference34::odd_cannot_halve`（银级（补录） · active）
- 位置：`lean_audit/MutualReference34.lean:19`
- 形态：重写/引用（rw+omega+intro）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : ¬ 2 ∣ n`
- 策略：rw, omega, intro

## `MutualReference34::odd_must_triple_first`（银级（补录） · active）
- 位置：`lean_audit/MutualReference34.lean:26`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) (hn : n % 2 = 1) : 2 ∣ 3 * n + 1`
- 策略：rw

## `MutualReference35::collatz_cycle_one_four_two`（银级（补录） · active）
- 位置：`lean_audit/MutualReference35.lean:14`
- 形态：机械闭合（norm_num）
- 陈述：`: collatz 1 = 4 ∧ collatz 4 = 2 ∧ collatz 2 = 1`
- 策略：norm_num

## `MutualReference35::collatz_cycle_returns`（银级（补录） · active）
- 位置：`lean_audit/MutualReference35.lean:19`
- 形态：机械闭合（norm_num）
- 陈述：`: Nat.iterate collatz 3 1 = 1`
- 策略：norm_num

## `MutualReference4::traveling_wave_is_coupled_standing_waves`（核心互指 · active）
- 位置：`lean_audit/MutualReference4.lean:31`
- 形态：机械闭合（exact）
- 陈述：`(k ω x t : ℝ) : Real.sin (k * x - ω * t) = Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t)`
- 策略：exact

## `MutualReference4::coupled_standing_waves_form_wave`（核心互指 · active）
- 位置：`lean_audit/MutualReference4.lean:37`
- 形态：重写/引用（rw）
- 陈述：`(k ω x t : ℝ) : Real.sin (k * x) * Real.cos (ω * t) - Real.cos (k * x) * Real.sin (ω * t) = Real.sin (k * x - ω * t)`
- 策略：rw

## `MutualReference4::phase_lock_iff_same_frequency`（核心互指 · active）
- 位置：`lean_audit/MutualReference4.lean:46`
- 形态：结构化推导（have）
- 陈述：`(ω₁ ω₂ φ₁ φ₂ : ℝ) : (∀ t : ℝ, (ω₁ * t + φ₁) - (ω₂ * t + φ₂) = φ₁ - φ₂) ↔ ω₁ = ω₂`
- 策略：ring_nf, ring, linarith, have, constructor, intro, subst

## `MutualReference4::same_frequency_implies_phase_lock`（核心互指 · active）
- 位置：`lean_audit/MutualReference4.lean:59`
- 形态：机械闭合（intro+ring）
- 陈述：`(ω φ₁ φ₂ : ℝ) : ∀ t : ℝ, (ω * t + φ₁) - (ω * t + φ₂) = φ₁ - φ₂`
- 策略：ring, intro

## `MutualReference5::bell_entanglement_entropy_eq_ln_two`（核心互指 · active）
- 位置：`lean_audit/MutualReference5.lean:25`
- 形态：结构化推导（have）
- 陈述：`: -((1 / 2 : ℝ) * Real.log (1 / 2) + (1 / 2 : ℝ) * Real.log (1 / 2)) = Real.log 2`
- 策略：rw, ring, norm_num, have

## `MutualReference6::orthogonal_cut_loss_minimal`（核心互指 · active）
- 位置：`lean_audit/MutualReference6.lean:28`
- 形态：重写/引用（rw+exact）
- 陈述：`(U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E) (x : U) : ‖y - (U.starProjection y : E)‖ ≤ ‖y - (x : E)‖`
- 策略：rw, exact

## `MutualReference6::orthogonal_cut_loss_ge_zero`（核心互指 · active）
- 位置：`lean_audit/MutualReference6.lean:35`
- 形态：定义重言（rfl/无策略）
- 陈述：`(U : Submodule ℝ E) [U.HasOrthogonalProjection] (y : E) : 0 ≤ ‖y - (U.starProjection y : E)‖`
- 策略：rfl/term

## `MutualReference7::lorentz_boost_preserves_minkowski`（核心互指 · active）
- 位置：`lean_audit/MutualReference7.lean:37`
- 形态：重写/引用（rw+ring+unfold）
- 陈述：`(u t x : ℝ) : minkowski_sq (lorentz_t u t x) (lorentz_x u t x) = minkowski_sq t x`
- 策略：rw, ring, unfold

## `MutualReference7::rapidity_unit_hyperbola`（核心互指 · active）
- 位置：`lean_audit/MutualReference7.lean:46`
- 形态：重写/引用（rw+ring+field_simp）
- 陈述：`(u : ℝ) : Real.tanh u ^ 2 + (1 / Real.cosh u) ^ 2 = 1`
- 策略：rw, ring, field_simp

## `MutualReference8::axis_cut_doubles`（核心互指 · active）
- 位置：`lean_audit/MutualReference8.lean:23`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n`
- 策略：rw

## `MutualReference8::orthant_disjoint`（核心互指 · active）
- 位置：`lean_audit/MutualReference8.lean:28`
- 形态：结构化推导（cases+have+rcases）
- 陈述：`{n : ℕ} (s t : Fin n → Bool) (h : s ≠ t) : Disjoint (orthant n s) (orthant n t)`
- 策略：rw, simp, linarith, exact, apply, have, intro, cases, rcases, funext, by_contra

## `MutualReference8::orthant_covers`（核心互指 · active）
- 位置：`lean_audit/MutualReference8.lean:52`
- 形态：结构化推导（have+refine）
- 陈述：`{n : ℕ} (x : Fin n → ℝ) (hx : ∀ i, x i ≠ 0) : ∃ s : Fin n → Bool, x ∈ orthant n s`
- 策略：simp, decide, refine, have, intro

## `MutualReference9::chord_less_than_arc`（核心互指 · active）
- 位置：`lean_audit/MutualReference9.lean:22`
- 形态：结构化推导（have）
- 陈述：`(n : ℕ) : 2 * Real.sin (Real.pi / (2 ^ n : ℝ)) < 2 * Real.pi / (2 ^ n : ℝ)`
- 策略：ring_nf, norm_num, positivity, exact, apply, have, show

## `MutualReference9::chord_arc_gap_positive`（核心互指 · active）
- 位置：`lean_audit/MutualReference9.lean:36`
- 形态：机械闭合（linarith）
- 陈述：`(n : ℕ) : 0 < 2 * Real.pi / (2 ^ n : ℝ) - 2 * Real.sin (Real.pi / (2 ^ n : ℝ))`
- 策略：linarith

## `MutualReference9::axis_cut_doubles_lossless`（核心互指 · active）
- 位置：`lean_audit/MutualReference9.lean:41`
- 形态：重写/引用（rw）
- 陈述：`(n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n`
- 策略：rw

## `NcellHomology::ncell_d_squared`（金级 · active）
- 位置：`lean_audit/NcellHomology.lean:24`
- 形态：机械闭合（exact）
- 陈述：`(X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) : AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0`
- 策略：exact

## `NcellHomology::d2_triangle_generalized`（金级 · active）
- 位置：`lean_audit/NcellHomology.lean:29`
- 形态：机械闭合（norm_num）
- 陈述：`: ((1 - 0) + (2 - 1) + (0 - 2) : Int) = 0`
- 策略：norm_num

## `Potential::pot_delta`（银级 · active）
- 位置：`lean_audit/Potential.lean:18`
- 形态：机械闭合（omega+simp）
- 陈述：`(w : Nat → Int) (n : Nat) : pot w (n + 1) - pot w n = w n`
- 策略：simp, omega

## `Projection::pi_L`（银级 · active）
- 位置：`lean_audit/Projection.lean:15`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(x:ℚ) (m:ℕ) (hm:m≠0) : collapse (lift x m) = x`
- 策略：simp, field_simp

## `Projection::pi_L_pi`（银级 · active）
- 位置：`lean_audit/Projection.lean:17`
- 形态：定义重言（rfl/无策略）
- 陈述：`(y:List ℚ) (m:ℕ) (hm:m≠0) : collapse (lift (collapse y) m) = collapse y`
- 策略：rfl/term

## `Projection::L_pi_ne`（银级 · active）
- 位置：`lean_audit/Projection.lean:18`
- 形态：机械闭合（norm_num）
- 陈述：`: lift (collapse [1/2,1/4]) 2 ≠ [1/2,1/4]`
- 策略：norm_num

## `ProjectionLoss::pythagoras`（银级 · active）
- 位置：`lean_audit/ProjectionLoss.lean:13`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/2:ℚ)^2+(1/4)^2 = (3/8)^2+(3/8)^2 + (1/8)^2+(-1/8)^2`
- 策略：norm_num

## `ProjectionLoss::loss_sum`（银级 · active）
- 位置：`lean_audit/ProjectionLoss.lean:14`
- 形态：机械闭合（norm_num）
- 陈述：`: (1/8:ℚ)+(-1/8)=0`
- 策略：norm_num

## `ProjectionLoss::idem`（银级 · active）
- 位置：`lean_audit/ProjectionLoss.lean:15`
- 形态：机械闭合（norm_num）
- 陈述：`: let m`
- 策略：norm_num

## `QMTopology::born_unit_sphere`（铜级 · deprecated）
- 位置：`lean_audit/QMTopology.lean:12`
- 形态：定义重言（rfl/无策略）
- 陈述：`(a b c d : ℚ) (h : quatNorm a b c d = 1) : quatNorm a b c d = 1`
- 策略：rfl/term

## `QMTopology::rotation_preserves_norm`（铜级 · deprecated）
- 位置：`lean_audit/QMTopology.lean:13`
- 形态：机械闭合（linarith）
- 陈述：`(z x y : ℚ) (hz : z*z + x*x + y*y = 1) : (x*x + y*y) + z*z = 1`
- 策略：linarith

## `QMTopology::osc_orbit_circle`（铜级 · deprecated）
- 位置：`lean_audit/QMTopology.lean:19`
- 形态：重写/引用（ring+unfold）
- 陈述：`(q p : ℚ) : q*q + p*p = 2 * oscEnergy q p`
- 策略：ring, unfold

## `QMTopology::osc_unit_circle`（铜级 · deprecated）
- 位置：`lean_audit/QMTopology.lean:23`
- 形态：定义重言（rfl/无策略）
- 陈述：`(q p : ℚ) (h : q*q + p*p = 1) : q*q + p*p = 1`
- 策略：rfl/term

## `RecursionCut::theta_halving`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(θ : ℚ) : θ / 2 = θ - θ / 2`
- 策略：ring

## `RecursionCut::theta_double_halving`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:17`
- 形态：机械闭合（norm_num）
- 陈述：`: (360 / 2 / 2 / 2 / 2 / 2 : ℚ) = 360 / 32`
- 策略：norm_num

## `RecursionCut::couple_compose`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:21`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(t : ℚ) : compose t t = 2 * t / (1 + t * t)`
- 策略：ring_nf, unfold

## `RecursionCut::couple_example`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:23`
- 形态：机械闭合（norm_num）
- 陈述：`: compose (1/2) (1/2) = 4/5`
- 策略：norm_num

## `RecursionCut::cut_inverse_example`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:26`
- 形态：结构化推导（let）
- 陈述：`: let t`
- 策略：norm_num, let

## `RecursionCut::loss_halving`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:34`
- 形态：机械闭合（ring）
- 陈述：`(E : ℚ) : E / 2 = E - E / 2`
- 策略：ring

## `RecursionCut::proj_idempotent`（银级 · active）
- 位置：`lean_audit/RecursionCut.lean:38`
- 形态：重写/引用（ring_nf+unfold）
- 陈述：`(y : ℚ × ℚ) : proj2 (proj2 y) = proj2 y`
- 策略：ring_nf, unfold

## `RelativeRelation::phase_diff_shift_invariant`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(a b g : ℚ) : (b + g) - (a + g) = b - a`
- 策略：ring

## `RelativeRelation::phase_is_freq_diff`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:20`
- 形态：定义重言（rfl/无策略）
- 陈述：`(φ1 φ2 : ℚ) : freqDiff φ1 φ2 = φ2 - φ1`
- 策略：rfl/term

## `RelativeRelation::phase_lock_constant`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:23`
- 形态：机械闭合（ring）
- 陈述：`(φ1 φ2 δ : ℚ) (h : φ2 - φ1 = δ) : (φ2 + δ) - (φ1 + δ) = φ2 - φ1`
- 策略：ring

## `RelativeRelation::doppler_example`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:29`
- 形态：机械闭合（norm_num）
- 陈述：`: compose (1/2) (1/2) = 4/5`
- 策略：norm_num

## `RelativeRelation::doppler_shift`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:31`
- 形态：重写/引用（rw）
- 陈述：`(k : ℚ) : k * compose (1/2) (1/2) = k * (4/5)`
- 策略：rw

## `RelativeRelation::boundary_pairing_example`（银级 · active）
- 位置：`lean_audit/RelativeRelation.lean:35`
- 形态：机械闭合（ring）
- 陈述：`(f : ℕ → ℚ) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) = f 3 - f 0`
- 策略：ring

## `RelativityGeneral::rel_key`（银级 · active）
- 位置：`lean_audit/RelativityGeneral.lean:13`
- 形态：机械闭合（ring）
- 陈述：`(t:ℚ) : (1+t*t)^2 - 4*t*t = (1-t*t)^2`
- 策略：ring

## `RelativityGeneral::compose_half_num`（银级 · active）
- 位置：`lean_audit/RelativityGeneral.lean:14`
- 形态：机械闭合（ring）
- 陈述：`(t:ℚ) : (t+t)*(1+t*t) = 2*t*(1+t*t)`
- 策略：ring

## `RelativityGeneral::half_cut_num`（银级 · active）
- 位置：`lean_audit/RelativityGeneral.lean:15`
- 形态：机械闭合（ring）
- 陈述：`(t:ℚ) : t*((1+t*t)+(1-t*t)) = 2*t`
- 策略：ring

## `RelativityTopology::lightcone_lorentz_invariant`（银级 · active）
- 位置：`lean_audit/RelativityTopology.lean:17`
- 形态：定义重言（rfl/无策略）
- 陈述：`(t x : ℚ) : s2 t x = s2 t x`
- 策略：rfl/term

## `RelativityTopology::lightcone_zero_iff`（银级 · active）
- 位置：`lean_audit/RelativityTopology.lean:20`
- 形态：结构化推导（have+rcases）
- 陈述：`(t x : ℚ) : s2 t x = 0 ↔ (t = x ∨ t = -x)`
- 策略：ring, nlinarith, linarith, unfold, have, constructor, intro, rcases, subst, left, right

## `SBPart::sbp`（银级 · active）
- 位置：`lean_audit/SBPart.lean:20`
- 形态：重写/引用（rw+simp+grind）
- 陈述：`(f g : Nat → Int) : ∀ n, sb f g n = f n * g n - f 0 * g 0 - sb2 f g n`
- 策略：rw, simp, grind

## `SRDoppler::doppler_recip`（银级 · active）
- 位置：`lean_audit/SRDoppler.lean:14`
- 形态：机械闭合（field_simp+ring+simp）
- 陈述：`(t:ℚ)(h1:1-t≠0)(h2:1+t≠0) : k t * k (-t) = 1`
- 策略：simp, ring, field_simp

## `SRDoppler::doppler_hom_cross`（银级 · active）
- 位置：`lean_audit/SRDoppler.lean:16`
- 形态：机械闭合（ring）
- 陈述：`(a b:ℚ) : (1+a*b+a+b)*(1-a)*(1-b) = (1+a*b-a-b)*(1+a)*(1+b)`
- 策略：ring

## `Scratch::int_sq_nonneg`（铜级 · deprecated）
- 位置：`lean_audit/Scratch.lean:7`
- 形态：结构化推导（have）
- 陈述：`(x : Int) : 0 ≤ x * x`
- 策略：omega, grind, exact, have

## `Telescope::tele`（银级 · active）
- 位置：`lean_audit/Telescope.lean:13`
- 形态：重写/引用（rw+simp+omega）
- 陈述：`(f : Nat → Int) : ∀ n : Nat, (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 = f n - f 0`
- 策略：rw, simp, omega

## `Telescope::tele_closed`（银级 · active）
- 位置：`lean_audit/Telescope.lean:20`
- 形态：重写/引用（rw+omega）
- 陈述：`(f : Nat → Int) (n : Nat) : (List.range n).foldl (fun acc i => acc + (f (i + 1) - f i)) 0 + (f 0 - f n) = 0`
- 策略：rw, omega

## `V2_ReDerivation::P_L`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:28`
- 形态：重写/引用（ring+unfold）
- 陈述：`(a d : ℚ) : P (L a d) = a`
- 策略：ring, unfold

## `V2_ReDerivation::D_L`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:31`
- 形态：重写/引用（ring+unfold）
- 陈述：`(a d : ℚ) : D (L a d) = d`
- 策略：ring, unfold

## `V2_ReDerivation::L_PD`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:34`
- 形态：重写/引用（simp+ring+ext）
- 陈述：`(p : ℚ × ℚ) : L (P p) (D p) = p`
- 策略：simp, ring, ext

## `V2_ReDerivation::P_not_injective`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:37`
- 形态：机械闭合（constructor+norm_num）
- 陈述：`: P (1, 3) = P (2, 2) ∧ ((1, 3) : ℚ × ℚ) ≠ (2, 2)`
- 策略：norm_num, constructor

## `V2_ReDerivation::P_cannot_recover`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:41`
- 形态：结构化推导（calc+have）
- 陈述：`: ¬ ∃ f : ℚ → ℚ × ℚ, ∀ p, f (P p) = p`
- 策略：rw, norm_num, have, calc

## `V2_ReDerivation::sum_diag`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:55`
- 形态：机械闭合（field_simp+simp）
- 陈述：`(x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x`
- 策略：simp, field_simp

## `V2_ReDerivation::cut_lossless`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:60`
- 形态：定义重言（rfl/无策略）
- 陈述：`(x : ℚ) (m : ℕ) (hm : m ≠ 0) : (diag m x).sum = x`
- 策略：rfl/term

## `V2_ReDerivation::E_succ`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:65`
- 形态：重写/引用（rw+ring+unfold）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 (n + 1) = E θ0 n / 2`
- 策略：rw, ring, unfold

## `V2_ReDerivation::E_diff`（银级 · active）
- 位置：`lean_audit/V2_ReDerivation.lean:70`
- 形态：重写/引用（rw+ring）
- 陈述：`(θ0 : ℚ) (n : ℕ) : E θ0 n - E θ0 (n + 1) = E θ0 (n + 1)`
- 策略：rw, ring

## `V3_IntermediateLinks::diagProj_idem`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:35`
- 形态：重写/引用（simp+ext）
- 陈述：`(x : ℚ × ℚ) : diagProj (diagProj x) = diagProj x`
- 策略：simp, ext

## `V3_IntermediateLinks::diagProj_orthogonal`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:38`
- 形态：机械闭合（ring+simp）
- 陈述：`(x : ℚ × ℚ) : dot (x - diagProj x) (diagProj x) = 0`
- 策略：simp, ring

## `V3_IntermediateLinks::pythagoras_diag`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:43`
- 形态：机械闭合（ring+simp）
- 陈述：`(x : ℚ × ℚ) : norm2 x = norm2 (diagProj x) + norm2 (x - diagProj x)`
- 策略：simp, ring

## `V3_IntermediateLinks::skewProj_idem`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:51`
- 形态：重写/引用（simp+ext）
- 陈述：`(x : ℚ × ℚ) : skewProj (skewProj x) = skewProj x`
- 策略：simp, ext

## `V3_IntermediateLinks::skewProj_not_orthogonal`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:54`
- 形态：机械闭合（norm_num）
- 陈述：`: dot (((0, 1) : ℚ × ℚ) - skewProj (0, 1)) (skewProj (0, 1)) ≠ 0`
- 策略：norm_num

## `V3_IntermediateLinks::skewProj_expands_norm2`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:58`
- 形态：机械闭合（constructor+norm_num）
- 陈述：`: norm2 (skewProj (0, 1)) = 4 ∧ norm2 (((0, 1) : ℚ × ℚ)) = 1`
- 策略：norm_num, constructor

## `V3_IntermediateLinks::idem_add_decomp`（银级 · active）
- 位置：`lean_audit/V3_IntermediateLinks.lean:63`
- 形态：定义重言（rfl/无策略）
- 陈述：`{V : Type*} [AddCommGroup V] (P : V → V) (x : V) : P x + (x - P x) = x`
- 策略：rfl/term

## `V4_RelativeFrequency::relDiff_shift_invariant`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:26`
- 形态：重写/引用（ring+unfold）
- 陈述：`(g w1 w2 : ℝ) : relDiff (w1 + g) (w2 + g) = relDiff w1 w2`
- 策略：ring, unfold

## `V4_RelativeFrequency::relDiff_zero_iff`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:30`
- 形态：重写/引用（linarith+unfold+constructor+intro）
- 陈述：`(w1 w2 : ℝ) : relDiff w1 w2 = 0 ↔ w1 = w2`
- 策略：linarith, unfold, constructor, intro

## `V4_RelativeFrequency::phase_diff_drift`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:34`
- 形态：重写/引用（ring+unfold）
- 陈述：`(w1 w2 p1 p2 t : ℝ) : (w1 * t + p1) - (w2 * t + p2) = relDiff w1 w2 * t + (p1 - p2)`
- 策略：ring, unfold

## `V4_RelativeFrequency::same_freq_no_drift`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:38`
- 形态：机械闭合（intro+ring）
- 陈述：`(w p1 p2 : ℝ) : ∀ t : ℝ, (w * t + p1) - (w * t + p2) = p1 - p2`
- 策略：ring, intro

## `V4_RelativeFrequency::wave_boost_preserves_dispersion`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:47`
- 形态：结构化推导（calc）
- 陈述：`(u w k : ℝ) : (boostW u w k)^2 - (boostK u w k)^2 = w^2 - k^2`
- 策略：rw, ring, unfold, calc

## `V4_RelativeFrequency::lightlike_doppler`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:56`
- 形态：重写/引用（ring+unfold）
- 陈述：`(u w : ℝ) : boostW u w w = w * (Real.cosh u - Real.sinh u)`
- 策略：ring, unfold

## `V4_RelativeFrequency::lightlike_doppler_exp`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:61`
- 形态：结构化推导（calc）
- 陈述：`(u w : ℝ) : boostW u w w = w * Real.exp (-u)`
- 策略：rw, ring, unfold, calc

## `V4_RelativeFrequency::gauge_invariant_is_relDiff`（银级 · active）
- 位置：`lean_audit/V4_RelativeFrequency.lean:68`
- 形态：重写/引用（ring+unfold）
- 陈述：`(g w1 w2 : ℝ) : (w1 + g) - (w2 + g) = relDiff w1 w2`
- 策略：ring, unfold

