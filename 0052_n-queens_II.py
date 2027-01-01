class Solution:
    def totalNQueens(self, n: int) -> int:
        full_mask = (1 << n) - 1

        def backtrack(cols: int, diag1: int, diag2: int) -> int:
            if cols == full_mask:
                return 1

            count = 0
            available = full_mask & ~(cols | diag1 | diag2)
            while available:
                bit = available & -available
                available -= bit
                count += backtrack(
                    cols | bit,
                    (diag1 | bit) << 1,
                    (diag2 | bit) >> 1,
                )
            return count

        total = 0
        half = n // 2
        for col in range(half):
            bit = 1 << col
            total += backtrack(bit, bit << 1, bit >> 1)
        total *= 2

        if n & 1:
            bit = 1 << half
            total += backtrack(bit, bit << 1, bit >> 1)

        return total