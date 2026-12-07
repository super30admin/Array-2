#Problem 3
# We go cell by cell and count how many live neighbors it has.
# We mark transitions with temporary values: 2 (alive → dead) and 3 (dead → alive).
# Then, we finalize the board by converting 2 → 0 and 3 → 1.

#T: O(m*n)

#S: O(1)


class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        m, n = len(board), len(board[0])
        dirs = [(0,1), (1,1), (1,0), (1,-1), (-1,-1), (0, -1), (-1,0), (-1,1)]

        def getCount(i, j):
            count = 0
            for dx, dy in dirs:
                r, c = i + dx, j + dy
                if 0 <= r < m and 0 <= c < n:
                    if board[r][c] == 1 or board[r][c] == 2:
                        count += 1

            return count

        for r in range(m):
            for c in range(n):
                cnt = getCount(r, c)

                if board[r][c] == 0 and cnt == 3:
                    board[r][c] = 3

                if board[r][c] == 1 and (cnt > 3 or cnt < 2):
                    board[r][c] = 2

        for r in range(m):
            for c in range(n):
                if board[r][c] == 2:
                    board[r][c] = 0

                elif board[r][c] == 3:
                    board[r][c] = 1