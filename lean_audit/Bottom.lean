/-
┌─ 来源（阿余口径）──────────────
│ delta 全套（DEC 离散差分，口径 distinction_standard_v4）
├─ 人话（证什么）────────────────
│ 证离散差分 delta 的线性/Leibniz/telescoping/Dirichlet 非负等 21 条。
├─ 参考文献────────────────────
│ 自造 Int 定义，omega/simp（未接 Mathlib 链复形）
├─ 状态────────────────────────
│ 银级·exit 0（但部分为自造定义，金级真接见 MutualReference 系列）
-/
def delta (f : Int → Int) (u v : Int) : Int := f v - f u

theorem delta_const (c u v : Int) : delta (fun _ => c) u v = 0 := by
  simp [delta]

theorem delta_lin (f g : Int → Int) (a b u v : Int) : delta (fun x => a * f x + b * g x) u v = a * delta f u v + b * delta g u v := by
  simp [delta]
  rw [Int.mul_sub, Int.mul_sub]
  omega

theorem delta_neg (f : Int → Int) (u v : Int) : delta (fun x => - f x) u v = - delta f u v := by
  simp [delta]; omega

theorem delta_sub (f g : Int → Int) (u v : Int) : delta (fun x => f x - g x) u v = delta f u v - delta g u v := by
  simp [delta]; omega

theorem delta_telescope3 (f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) = f 3 - f 0 := by
  omega

theorem delta_zero_iff (f : Int → Int) (u v : Int) : delta f u v = 0 ↔ f v = f u := by
  simp [delta]
  omega

theorem delta_add (f g : Int → Int) (u v : Int) : delta (fun x => f x + g x) u v = delta f u v + delta g u v := by
  simp [delta]; omega

theorem delta_antisym (f : Int → Int) (u v : Int) : delta f u v = - delta f v u := by
  simp [delta]; omega

theorem delta_telescope4 (f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 4 - f 3) = f 4 - f 0 := by
  omega

theorem delta_zero_self (f : Int → Int) (u : Int) : delta f u u = 0 := by
  simp [delta]

theorem delta_mul (f g : Int → Int) (u v : Int) :
    delta (fun x => f x * g x) u v = g v * delta f u v + f u * delta g u v := by
  simp [delta]
  rw [Int.mul_sub, Int.mul_sub]
  rw [Int.mul_comm (g v) (f v), Int.mul_comm (g v) (f u)]
  omega

theorem delta_cycle3_zero (f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 0 - f 2) = 0 := by
  omega

theorem delta_cycle4_zero (f : Int → Int) : (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3) = 0 := by
  omega

theorem stokes_additivity (f : Int → Int) :
    (f 1 - f 0) + (f 2 - f 1) + (f 3 - f 2) + (f 0 - f 3)
    = ((f 1 - f 0) + (f 3 - f 1) + (f 0 - f 3)) + ((f 2 - f 1) + (f 3 - f 2) + (f 1 - f 3)) := by
  omega

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg h' h'
    grind

theorem dirichlet2_nonneg (a b : Int) : 0 ≤ a * a + b * b := by
  have ha := int_sq_nonneg a; have hb := int_sq_nonneg b; omega

theorem dirichlet4_nonneg (a b c d : Int) : 0 ≤ a * a + b * b + c * c + d * d := by
  have ha := int_sq_nonneg a; have hb := int_sq_nonneg b; have hc := int_sq_nonneg c; have hd := int_sq_nonneg d
  omega

theorem dirichlet_delta2_nonneg (f : Int → Int) : 0 ≤ delta f 0 1 * delta f 0 1 + delta f 1 2 * delta f 1 2 := by
  have h1 := int_sq_nonneg (delta f 0 1); have h2 := int_sq_nonneg (delta f 1 2); omega

theorem dirichlet_weighted2_nonneg (f : Int → Int) (c1 c2 : Int) (h1 : 0 ≤ c1) (h2 : 0 ≤ c2) :
    0 ≤ c1 * (delta f 0 1 * delta f 0 1) + c2 * (delta f 1 2 * delta f 1 2) := by
  have s1 := int_sq_nonneg (delta f 0 1); have s2 := int_sq_nonneg (delta f 1 2)
  have m1 := Int.mul_nonneg h1 s1; have m2 := Int.mul_nonneg h2 s2
  omega

theorem delta_const_add (f : Int → Int) (c : Int) (u v : Int) : delta (fun x => f x + c) u v = delta f u v := by
  simp [delta]; omega

theorem summation_by_parts2 (f0 f1 g0 g1 : Int) :
    f0 * (g1 - g0) = f1 * g1 - f0 * g0 - g1 * (f1 - f0) := by
  rw [Int.mul_sub, Int.mul_sub]
  grind
