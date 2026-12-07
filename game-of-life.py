"""
According to Wikipedia's article: "The Game of Life, also known simply as Life, is a cellular automaton devised by the British mathematician John Horton Conway in 1970."

The board is made up of an m x n grid of cells, where each cell has an initial state: live (represented by a 1) or dead (represented by a 0). Each cell interacts with its eight neighbors (horizontal, vertical, diagonal) using the following four rules (taken from the above Wikipedia article):

Any live cell with fewer than two live neighbors dies as if caused by under-population.
Any live cell with two or three live neighbors lives on to the next generation.
Any live cell with more than three live neighbors dies, as if by over-population.
Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
The next state of the board is determined by applying the above rules simultaneously to every cell in the current state of the m x n grid board. In this process, births and deaths occur simultaneously.

Given the current state of the board, update the board to reflect its next state.

Note that you do not need to return anything.

Time Complexity : O(2(m *n))
Space Complexity : O(1)
"""

class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        dir = [(-1,0), (-1,1), (0,1), (1,1), (1,0), (1,-1), (0,-1), (-1,-1)]
        for r in range(0,m):
            for c in range(0,n):
                if board[r][c] == 0 or board[r][c] == 2:
                    count = 0
                    for i,j in dir:
                        r1 = r + i
                        c1 = c + j
                        if (r1 >= 0 and r1 < m) and (c1 >= 0 and c1 < n): 
                            if board[r1][c1] == 1 or board[r1][c1] == 3:
                                count += 1
                    if count == 3:
                        board[r][c] = 2
                else:
                    count = 0
                    for i,j in dir:
                        r1 = r + i
                        c1 = c + j
                        if (r1 >= 0 and r1 < m) and (c1 >= 0 and c1 < n):
                            if board[r1][c1] == 1 or board[r1][c1] == 3:
                                count += 1
                    if count < 2 or count > 3:
                        board[r][c] = 3
        print(board)
        for r in range(0,m):
            for c in range(0,n):
                if board[r][c] == 2:
                    board[r][c] = 1
                if board[r][c] == 3:
                    board[r][c] = 0