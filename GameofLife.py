class Solution:
    def gameOfLife(self, board):
        # I check each cell and count how many live neighbors it has.
        # I use temporary values to mark cells that will change in the next generation.
        # After checking the entire board, I update the temporary values to 0s and 1s.

        rows = len(board)
        cols = len(board[0])

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        for r in range(rows):
            for c in range(cols):
                live_neighbors = 0

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < rows and 0 <= nc < cols:
                        if abs(board[nr][nc]) == 1:
                            live_neighbors += 1

                if board[r][c] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[r][c] = -1

                else:
                    if live_neighbors == 3:
                        board[r][c] = 2

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == -1:
                    board[r][c] = 0
                elif board[r][c] == 2:
                    board[r][c] = 1


# Time Complexity: O(m * n) - Each cell checks its 8 neighbors.
# Space Complexity: O(1) - The board is updated in place using temporary values.