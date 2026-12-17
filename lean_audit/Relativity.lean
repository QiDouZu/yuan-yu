/- ⚠ DEPRECATED（作废）══════════════════════════════
来源：（已被 MutualReference7 的 Lorentz 保 s² 取代）
人话：此文件只有 7 个 example decide 的勾股数算例，登记却写「boost 保 s²」，thm=0。
参考文献：无有效引用
状态：铜级·deprecated：Lorentz 保 s² 已由 cosh²−sinh²=1 真证
════════════════════════════════════════════════ -/
-- Relativity.lean : 半快度×切×QM 有理核 = 尺子刻度。Int 交叉相乘（Core decide）。只量逻辑，不证物理。
def vpair (a b:Int) : Int×Int := (2*a*b, b*b+a*a)
def gpair (a b:Int) : Int×Int := (b*b+a*a, b*b-a*a)
example : vpair 1 2 = (4,5) := by decide
example : gpair 1 2 = (5,3) := by decide
example : vpair 1 2 = (2*1*2, 2*2+1*1) := by decide
example : ((5*4*3)*2 : Int) = (3*5*(5+3))*1 := by decide
example : ((5*5)*(5*5-4*4) : Int) = (3*3)*(5*5) := by decide
example : ((3*3)*(5*5)+(4*4)*(5*5) : Int) = (5*5)*(5*5) := by decide
example : ((3*3-4*4)*(3*3-4*4)+(4*3+3*4)*(4*3+3*4) : Int) = 25*25 := by decide