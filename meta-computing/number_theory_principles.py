# -*- coding: utf-8 -*-
"""
number_theory_principles.py —— 数论原理（基数 base 可改，不是写死 ÷2）

原理（base = 配对基数，lift = 升维系数，都可改）：
  1. 切 cut        = ÷base（除以基数）
  2. 配对 paired   = 能被 base 整除（base 个一组）
  3. 跳步 jump     = ±1 换类（mod base）
  4. 补配对 complete = 补到能被 base 整除（+r，r 使 n+r ≡ 0 mod base）
  5. 升维 lift     = ×lift（保持 mod base 的类）
  6. 不变量 invariant = 收缩根（base 的幂）

÷2 只是 base=2 的实例；3n+1 只是 base=2, lift=3 的实例。
base 可改（2/3/5/10...），lift 可改。这是数论的灵活，不是写死的二进制。
"""
from fractions import Fraction as F

class NumberTheoryUnit:
    """数论单元：原理的可配置组合。base=配对基数，lift=升维系数。"""

    def __init__(self, base: int = 2, lift: int = 3):
        assert base >= 2, "基数 base 必须 ≥ 2"
        self.base = base
        self.lift = lift

    # 原理 2：配对（能被 base 整除 = base 个一组）
    def paired(self, n: int) -> bool:
        return n % self.base == 0

    # 原理 1：切 = ÷base（除以基数）
    def cut(self, n: int) -> int:
        assert n % self.base == 0, "切只作用于配对（能被 base 整除）"
        return n // self.base

    # 原理 3：跳步 = ±1 换类（mod base）
    def jump(self, n: int, direction: int = 1) -> int:
        return n + direction

    # 原理 4：补配对 = 补到能被 base 整除（+r，r = (base - n%base) % base）
    def complete(self, n: int) -> int:
        r = (-n) % self.base  # 使 n + r ≡ 0 mod base
        return n + r

    # 原理 5：升维 = ×lift（保持 mod base 的类，当 lift ≡ 1 mod base 时）
    def lift(self, n: int) -> int:
        return self.lift * n

    # 原理 4+5 组合：升维 + 补配对（落单 → 升维 → 补到可切）
    def lift_complete(self, n: int) -> int:
        m = self.lift * n
        return self.complete(m)

    # 原理 6：不变量 = 收缩根（消掉 base 因子后的核；base 的幂的核是 1）
    def invariant(self, n: int) -> int:
        m = n
        while m % self.base == 0 and m > 1:
            m //= self.base
        return m

    # 一步演化：配对 → 切减半；落单 → 升维补配对
    def step(self, n: int) -> int:
        return self.cut(n) if self.paired(n) else self.lift_complete(n)

    # 收敛到收缩根（或超限）
    def converge(self, n: int, max_steps: int = 1000) -> tuple:
        m, steps = n, 0
        while m != 1 and steps < max_steps:
            m = self.step(m)
            steps += 1
        return m, steps


# ---------- 测试 ----------
if __name__ == "__main__":
    print("=== 数论原理（基数 base 可改，不是写死 ÷2）===")

    # base=2（二进制，经典奇偶）
    u2 = NumberTheoryUnit(base=2, lift=3)
    assert u2.cut(4) == 2
    assert u2.complete(5) == 6       # 5 补到偶（+1）
    assert u2.lift_complete(5) == 16 # 3·5+1=16
    assert u2.invariant(16) == 1
    m, s = u2.converge(7)
    print(f"base=2, lift=3（3n+1）：7 → {m}（{s} 步）{'✓' if m==1 else '发散'}")

    # base=3（三进制，切 = ÷3）
    u3 = NumberTheoryUnit(base=3, lift=4)
    assert u3.paired(9) and not u3.paired(7)
    assert u3.cut(9) == 3            # ÷3
    assert u3.complete(7) == 9       # 7 补到 9（+2，能被 3 整除）
    print(f"base=3：7 补配对 → {u3.complete(7)}（+2 到能被 3 整除）")

    # base=10（十进制，切 = ÷10）
    u10 = NumberTheoryUnit(base=10, lift=3)
    assert u10.paired(100) and not u10.paired(33)
    assert u10.cut(100) == 10        # ÷10
    print(f"base=10：100 切 → {u10.cut(100)}（÷10）")

    print()
    print("=== 结论 ===")
    print("÷2 只是 base=2 的实例；base 可改（3=三进制、10=十进制）")
    print("数论是「进制」的灵活：切 = ÷base，配对 = base 个一组，补配对 = 补到 base 整除")
    print("之前写死 ÷2 是偷懒，现在 base 也是参数，数论的灵活回来了。")
