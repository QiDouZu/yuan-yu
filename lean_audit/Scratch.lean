/- ⚠ DEPRECATED（作废）══════════════════════════════
来源：无（草稿）
人话：纯算例草稿。
参考文献：无
状态：铁级·deprecated：草稿
════════════════════════════════════════════════ -/
theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg h' h'
    grind
