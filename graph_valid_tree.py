from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        visited = set()
        # we want to turn this edge list into an adjacency list
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        # we run a dfs
        def dfs(n,parent):
            visited.add(n)
            neighbors = adj[n]
            # iterate through our neighbours and ignore parents
            for neighbor in neighbors:
                if neighbor == parent:
                    continue
                
                # cycle detected
                if neighbor in visited:
                    return False
                
                # pass bad calls down the line back up
                if not (dfs(neighbor, n)):
                    return False
            return True

        
        
        return dfs(0,-1) and len(visited) == n
