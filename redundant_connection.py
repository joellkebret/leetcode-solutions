class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        
        # tree is undirected with no cycles
        # we have a graph with nodes 1-n
        # new edge added is new

        parent = list(range(len(edges)+1))

        # find connected components
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(a,b):
            rootA = find(a)
            rootB = find(b)

            # if they are already connected there's a cycle
            if rootA == rootB:
                return False
            
            parent[rootB] = rootA
            return True

        for a,b in edges:
            # if theres a cycle we know this is the added edge
            if not union(a,b):
                return [a,b]


