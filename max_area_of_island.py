class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        visited = set()
        maxArea = 0

        def dfs(r,c):
            # immediately mark this node visited
            visited.add((r,c))
            islandSize = 1
            for direction in directions:
                if r + direction[0] < 0 or r + direction[0] >= len(grid): continue
                if c + direction[1] < 0 or c + direction[1] >= len(grid[0]): continue

                if grid[r + direction[0]][c + direction[1]] == 1 and (r + direction[0], c + direction[1]) not in visited:
                    islandSize += dfs(r + direction[0], c + direction[1])
                
            return islandSize 

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea,dfs(r,c))
