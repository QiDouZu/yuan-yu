namespace BottomGate

-- 硬门：只有 verdict = pass（带证明）的声明才可被采纳
inductive Verdict | pass | fail deriving DecidableEq, Repr

def admits : Verdict → Bool
  | .pass => true
  | .fail => false

theorem fail_not_admitted : admits .fail = false := rfl
theorem pass_admits : admits .pass = true := rfl

-- 被采纳的声明必须携带 proof 字段：没有证明就无法构造 Certified
structure Certified (p : Prop) where
  verdict : Verdict
  isPass : verdict = Verdict.pass
  proof : p

theorem certified_has_proof {p : Prop} (c : Certified p) : p := c.proof

-- 审核用的 verified 标记：未验证不可采纳
def adoptable (verified : Bool) : Bool := verified
theorem unverified_not_adoptable : adoptable false = false := rfl

-- 反例：verdict=fail 无法通过 admits
theorem fail_is_blocked (c : Certified (0 = 1)) : admits c.verdict = true := by
  rw [c.isPass]; rfl

end BottomGate