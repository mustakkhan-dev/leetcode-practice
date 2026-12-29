from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []

        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count
        n = len(s)

        if n < total_len:
            return []

        target = Counter(words)
        res = []

        for offset in range(word_len):
            left = offset
            window = Counter()
            matched = 0

            for right in range(offset, n - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word in target:
                    window[word] += 1
                    matched += 1

                    while window[word] > target[word]:
                        left_word = s[left:left + word_len]
                        window[left_word] -= 1
                        matched -= 1
                        left += word_len

                    if matched == word_count:
                        res.append(left)
                else:
                    window.clear()
                    matched = 0
                    left = right + word_len

        return res