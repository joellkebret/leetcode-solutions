from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # going to use a bfs apporoach to this problem
        # start by marking a set of visited nodes, well store them in a tuple (row,col)
        visited = set()
        islands = 0
        directions = [(0,1), (0,-1),(1,0),(-1,0)]

        queue = deque()
        # Loop over the grid
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                # if we find a 1 there must be an island there, then run bfs over it
                if grid[r][c] == "1":
                    if (r,c) in visited: continue
                    islands+=1
                    queue.append((r,c))
                    while queue:
                        row,col = queue.popleft()
                        # detect cycles
                        if (row,col) in visited: continue
                        # verify if in bounds
                        for direction in directions:
                            if row + direction[0] < 0 or row + direction[0] >= len(grid): continue
                            if col + direction[1] < 0 or col + direction[1] >= len(grid[0]): continue
                            if grid[row+direction[0]][col+direction[1]] == "1":
                                queue.append((row + direction[0], col + direction[1]))
                                
                        # after we exhaust the neighbours add current node to visited
                        visited.add((row,col))

        return islands
