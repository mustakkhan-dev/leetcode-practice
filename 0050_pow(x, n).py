from decimal import Decimal, localcontext

class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        with localcontext() as ctx:
            ctx.prec = 50
            base = Decimal.from_float(x)
            exp = n
            if exp < 0:
                base = Decimal(1) / base
                exp = -exp

            res = Decimal(1)
            while exp > 0:
                if exp & 1:
                    res *= base
                exp >>= 1
                if exp > 0:
                    base *= base

            return float(res)