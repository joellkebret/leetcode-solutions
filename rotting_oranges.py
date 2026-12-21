from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # 0 = empty
        # 1 = fresh
        # 2 = rotted
        # neighbours of an orange becomes rotte
        # track the time it takes until no fresh oranges remain
        # we can use multisource bfs here, its an indirect variation because we are trying to find min time
        
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        q = deque([])

        time = 0
        fresh = 0 

        # we initialize our q with all the rotten oranges
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    q.append((row,col))
                elif grid[row][col] == 1:
                    fresh+=1
        
        # process the grid one minute at a time
        while q and fresh > 0:
            for i in range(len(q)):
                # every time we process one layer off the queue that counts as a minute
                row,col = q.popleft()
                for direction in directions:
                    # make sure new square is in bounds
                    if row + direction[0] < 0 or row + direction[0] >= len(grid): continue
                    if col + direction[1] < 0 or col + direction[1] >= len(grid[0]): continue

                    # ignore empty cells and already rotten oranges
                    if grid[row + direction[0]][col + direction[1]] == 0: continue
                    if grid[row + direction[0]][col + direction[1]] == 2: continue
                    # now it must be a fresh orange
                    grid[row + direction[0]][col + direction[1]] = 2
                    q.append((row + direction[0],col + direction[1]))
                    fresh -=1
            time +=1
        # there are still oranges that arent rotten
        if fresh > 0:
            return -1

        return time
