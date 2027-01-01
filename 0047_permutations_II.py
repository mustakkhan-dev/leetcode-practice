from collections import Counter

class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        counts = Counter(nums)
        res = []
        path = []
        n = len(nums)

        def backtrack() -> None:
            if len(path) == n:
                res.append(path.copy())
                return

            for val in counts:
                if counts[val] > 0:
                    path.append(val)
                    counts[val] -= 1
                    backtrack()
                    path.pop()
                    counts[val] += 1

        backtrack()
        return res