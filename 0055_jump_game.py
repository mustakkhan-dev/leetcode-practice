class Solution:
    def canJump(self, nums: list[int]) -> bool:
        farthest = 0
        last = len(nums) - 1

        for i, jump in enumerate(nums):
            if i > farthest:
                return False
            if i + jump > farthest:
                farthest = i + jump
            if farthest >= last:
                return True

        return True