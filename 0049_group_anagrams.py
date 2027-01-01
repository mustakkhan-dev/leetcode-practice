from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        a_ord = ord("a")

        for s in strs:
            counts = [0] * 26
            for ch in s:
                counts[ord(ch) - a_ord] += 1
            groups[tuple(counts)].append(s)

        return list(groups.values())