from collections import deque
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
    
        # this already kinds of sounds like a multisource bfs problem again
        # in this case the sources are border O's
        
        visited = set()
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        q = deque([])

        # add the border O's to the q
        rows, cols = len(board), len(board[0])

        # top and bottom row
        for i in range(cols):
            if board[0][i] == 'O' and (0,i) not in visited:
                q.append((0, i))
                visited.add((0, i))

            if board[rows-1][i] == 'O' and (rows-1,i) not in visited:
                q.append((rows-1, i))
                visited.add((rows-1, i))

        # first and last index of each row
        for i in range(rows):
            if board[i][0] == 'O' and (i,0) not in visited:
                q.append((i,0))
                visited.add((i,0))
            
            if board[i][cols-1] == 'O' and (i,cols-1) not in visited:
                q.append((i,cols-1))
                visited.add((i,cols-1))

        # now bfs
        while q:
            row,col = q.popleft()
            for direction in directions:
                # boundary, dupe and x checks
                if row + direction[0] < 0 or row + direction[0] >= rows: continue
                if col + direction[1] < 0 or col + direction[1] >= cols: continue
                if (row + direction[0], col + direction[1]) in visited: continue
                if board[row + direction[0]][col + direction[1]] == 'X': continue

                # must be an O so then add it to our visited set
                visited.add((row + direction[0], col + direction[1]))
                q.append((row + direction[0], col + direction[1]))

        # now loop over our grid and make any unvisted O's an x
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 'O' and (row,col) not in visited:
                    board[row][col] = 'X'
