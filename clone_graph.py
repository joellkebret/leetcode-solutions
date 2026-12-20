"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # handle cases with empty graph
        if not node:
            return None

        # this hashmap will map og -> copy
        nodes = {}

        def dfs(node):
            # in cases where a node was already visited, it would be in our hashmap
            # simply return the value in the hashmap
            if node in nodes:
                return nodes[node]

            # make a copy of our current node and add that as the value in the kv pair
            clone = Node(node.val)
            nodes[node] = clone

            # repeat this for all the neighbours
            # create a clone if its not already copied
            # otherwise just return it
            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)
