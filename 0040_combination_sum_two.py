class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        path = []
        n = len(candidates)

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                res.append(path.copy())
                return

            for i in range(start, n):
                val = candidates[i]
                if val > remaining:
                    break
                if i > start and val == candidates[i - 1]:
                    continue

                path.append(val)
                backtrack(i + 1, remaining - val)
                path.pop()

        backtrack(0, target)
        return res