from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set() 
        # valid positions we can move in
        directions = [(0,1),(0,-1),(1,0),(-1,0)]

        # in this problem we'll start from the treasure chests
        # this is a multi-source bfs example

        # we'll add our starting chests to the q
        q = deque([])

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    q.append((row,col))
                    visited.add((row,col))

        # traverse the grid from our treasure chests
        while q:
            row,col = q.popleft()

            for direction in directions:
                # skip visited squares
                if (row + direction[0],col + direction[1]) in visited:
                    continue

                # make sure the direction were going into is within the grid
                if row + direction[0] < 0 or row + direction[0] >= len(grid):
                    continue
                if col + direction[1] < 0 or col + direction[1] >= len(grid[0]):
                    continue
                
                # skip water
                if grid[row + direction[0]][col + direction[1]] == -1:
                    continue
                
                # must be land so mark it in the output and add to visited and queue
                q.append((row + direction[0], col + direction[1]))
                visited.add((row + direction[0], col + direction[1]))
                grid[row + direction[0]][col + direction[1]] = grid[row][col] + 1 
