class Solution:
    def countAndSay(self, n: int) -> str:
        current = "1"

        for _ in range(n - 1):
            parts = []
            i = 0
            length = len(current)

            while i < length:
                j = i + 1
                while j < length and current[j] == current[i]:
                    j += 1
                parts.append(str(j - i))
                parts.append(current[i])
                i = j

            current = "".join(parts)

        return current