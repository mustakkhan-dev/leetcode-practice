class Solution:
    def jump(self, nums: list[int]) -> int:
        last = len(nums) - 1
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(last):
            farthest = max(farthest, i + nums[i])

            if i == current_end:
                jumps += 1
                current_end = farthest
                if current_end >= last:
                    break

        return jumps