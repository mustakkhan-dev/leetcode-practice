class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        queens = [-1] * n
        full_mask = (1 << n) - 1
        row_templates = ["." * c + "Q" + "." * (n - 1 - c) for c in range(n)]

        def backtrack(row: int, cols: int, diag1: int, diag2: int) -> None:
            if row == n:
                res.append([row_templates[c] for c in queens])
                return

            available = full_mask & ~(cols | diag1 | diag2)
            while available:
                bit = available & -available
                available -= bit
                queens[row] = bit.bit_length() - 1
                backtrack(
                    row + 1,
                    cols | bit,
                    (diag1 | bit) << 1,
                    (diag2 | bit) >> 1,
                )

        backtrack(0, 0, 0, 0)
        return res