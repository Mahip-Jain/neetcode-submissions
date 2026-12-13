class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''

        so basically
        i just have to check if a number is repeated using a set
        for each row
        for each column
        and then for each of the nine 3x3 grid sub-boxes
        if at any point there is a repeated number return false

        '''
        # check rows and columns O(n^2)
        for i in range(9):
            column = set()
            row = set()
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in row:
                        return False
                    row.add(board[i][j])
                if board[j][i] != ".":
                    if board[j][i] in column:
                        return False
                    column.add(board[j][i])
        
        # check sub-grids
        for h in range(3):
            for i in range(3):
                subbox = set()
                for j in range(h*3, (h+1)*3):
                    for k in range(i*3, (i+1)*3):
                        if board[j][k] == ".":
                            continue
                        if board[j][k] in subbox:
                            return False
                        subbox.add(board[j][k])
        return True

