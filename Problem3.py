# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We use dummy values 2 and 3 to avoid mixing the new and old 0s and 1s. We do 2 passes, first to assign the new values and second to convert those to 0s and 1s.
#          2. When an 1 has 2 or 3 neighbors we update it to 3 and for all 0s with 3 neighbors we update it 2.
#          3. At the end, all alive 1s and 0s would be either 2 or 3, so we convert those to 1 and all the 1s left in the matrix would be the dead ones and we update those to 0.

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = len(board)
        cols = len(board[0])

        def countNeighbors(r,c):
            nei = 0
            for i in range(r-1, r+2):
                for j in range(c-1, c+2):
                    if ((i == r and j == c) or i < 0 or j < 0 or i == rows or j == cols):
                        continue
                    if board[i][j] in [1,3]:
                        nei += 1
            return nei

        for r in range(rows):
            for c in range(cols):
                nei = countNeighbors(r,c)

                if board[r][c]:
                    if nei in [2,3]:
                        board[r][c] = 3
                elif nei == 3:
                    board[r][c] = 2
        for r in range(rows):
            for c in range(cols):

                if board[r][c] in [2,3]:
                    board[r][c] = 1
                elif board[r][c] == 1:
                    board[r][c] = 0