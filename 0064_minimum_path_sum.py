from itertools import accumulate

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid[0])
        dp = list(accumulate(grid[0]))

        for r in range(1, len(grid)):
            row = grid[r]
            dp[0] += row[0]
            for c in range(1, n):
                dp[c] = min(dp[c], dp[c - 1]) + row[c]

        return dp[-1]