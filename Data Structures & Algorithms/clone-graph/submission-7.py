"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        self.cloned = {}
        return self.dfs(node)
    def dfs(self, node):
        if not node:
            return None
        if node in self.cloned:
            return self.cloned[node]
        
        copy = Node(node.val)
        self.cloned[node] = copy

        for neighbor in node.neighbors:
            copy.neighbors.append(self.dfs(neighbor))

        return copy