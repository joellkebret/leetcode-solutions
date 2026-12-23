class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        # assume graph is completely disconnected to begin
        components = n
        # assume every node is its parent to begin
        parent = list(range(n))

        # Once an edge is formed, change the parent
        # the first nodes root is marked as the parent
        def find(x):
            if parent[x] != x:
                # theres a connected component so search upwards
                parent[x] = find(parent[x])
            return parent[x]
        

        def union(a,b):
            # identifiy their respective group
            rootA = find(a)
            rootB = find(b)

            # already connected
            if rootA == rootB:
                return False
            
            # not connected so connect them
            parent[rootB] = rootA
            return True
        
        # Every time a union is found, there is one less component
        for a,b in edges:
            if union(a,b):
                components -= 1
        
        return components
