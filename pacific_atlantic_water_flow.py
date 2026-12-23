from collections import deque
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        # mxn island that borders the two oceans

        # pacific top left
        # atlantic bottom right

        pacific = set()
        atlantic = set()

        # add border points to appropriate set
        for col in range(len(heights[0])):
            pacific.add((0,col))
            atlantic.add((len(heights)-1,col))
        
        for row in range(len(heights)):
            pacific.add((row,0))
            atlantic.add((row,len(heights[0])-1))
        
        def bfs(visited):
            q = deque(visited)
            directions = [(0,1),(0,-1),(1,0),(-1,0)]

            while q:
                row, col = q.popleft()

                for direction in directions:
                    # within board
                    if row + direction[0] < 0 or row + direction[0] >= len(heights): continue
                    if col + direction[1] < 0 or col + direction[1] >= len(heights[0]): continue
                    # already visited
                    if (row + direction[0], col + direction[1]) in visited:
                        continue
                    
                    # if the neighbour can spill into the pacific
                    if heights[row + direction[0]][col + direction[1]] >= heights[row][col]:
                        visited.add((row + direction[0], col + direction[1]))
                        q.append((row + direction[0], col + direction[1]))
                
            return visited
        
        bfs(atlantic)
        bfs(pacific)

        
        return list(pacific & atlantic)
