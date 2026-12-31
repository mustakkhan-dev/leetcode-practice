class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empties = []

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empties.append((r, c))
                else:
                    bit = 1 << (int(val) - 1)
                    b = (r // 3) * 3 + (c // 3)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit

        ALL_DIGITS = 0x1FF
        n = len(empties)

        def backtrack(idx: int) -> bool:
            if idx ==n:
                return True

            best_i = idx
            best_mask = 0
            min_choices = 10

            for i in range(idx, n):
                r, c = empties[i]
                b = (r // 3) * 3 + (c // 3)
                mask = ALL_DIGITS & ~(rows[r] | cols[c] | boxes[b])
                if mask == 0:
                    return False
                choices = mask.bit_count()
                if choices < min_choices:
                    min_choices = choices
                    best_i = i
                    best_mask = mask

            empties[idx], empties[best_i] = empties[best_i], empties[idx]
            r, c = empties[idx]
            b = (r // 3) * 3 + (c // 3)

            while best_mask:
                bit = best_mask & -best_mask
                best_mask -= bit

                board[r][c] = str(bit.bit_length())
                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit

                if backtrack(idx + 1):
                    return True

                rows[r] ^= bit
                cols[c] ^= bit
                boxes[b] ^= bit

            board[r][c] = "."
            return False

        backtrack(0)