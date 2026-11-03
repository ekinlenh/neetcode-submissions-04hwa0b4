class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # check borders
        # if board[i][j] == '0', run DFS and mark w/ unique indicator ('2')
        # then, traverse through board again
        # if board[i][j] == '0' still, turn to an 'X'
        # otherwise if == '2', turn to a '0'

        rows = len(board)
        cols = len(board[0])

        def dfs(board, row, col):
            directions = [
                [1,0],
                [-1,0],
                [0,-1],
                [0,1]
            ]

            stack = [[row, col]]
            while stack:
                r, c = stack.pop()
                board[r][c] = '2'

                for d in directions:
                    nr = r + d[0]
                    nc = c + d[1]

                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols and board[nr][nc] == 'O':
                        stack.append([nr,nc])

        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1: # is a border element
                    if board[r][c] == 'O':
                        dfs(board, r, c)
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == '2':
                    board[r][c] = 'O'
                elif board[r][c] == 'O':
                    board[r][c] = 'X'