class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0
        star_idx = -1
        match_idx = 0
        s_len, p_len = len(s), len(p)

        while i < s_len:
            if j < p_len and (p[j] == s[i] or p[j] == "?"):
                i += 1
                j += 1
            elif j < p_len and p[j] == "*":
                star_idx = j
                match_idx = i
                j += 1
            elif star_idx != -1:
                j = star_idx + 1
                match_idx += 1
                i = match_idx
            else:
                return False

        while j < p_len and p[j] == "*":
            j += 1

        return j == p_len