class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res = []
        i = 0
        n = len(intervals)
        new_start, new_end = newInterval

        while i < n and intervals[i][1] < new_start:
            res.append(intervals[i].copy())
            i += 1

        while i < n and intervals[i][0] <= new_end:
            if intervals[i][0] < new_start:
                new_start = intervals[i][0]
            if intervals[i][1] > new_end:
                new_end = intervals[i][1]
            i += 1
        res.append([new_start, new_end])

        while i < n:
            res.append(intervals[i].copy())
            i += 1

        return res