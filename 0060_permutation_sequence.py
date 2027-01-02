from math import factorial

class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(i) for i in range(1, n + 1)]
        k -= 1
        fact = factorial(n - 1)
        res = []

        for i in range(n -1, -1, -1):
            idx, k = divmod(k, fact)
            res.append(digits.pop(idx))
            if i > 0:
                fact //= i

        return "".join(res)