"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        oldToNew = {}
        queue = deque()
        copy = Node(node.val)
        oldToNew[node] = copy
        queue.append(node)

        while queue:
            cur = queue.popleft()
            copy = oldToNew[cur]
            for neighbor in cur.neighbors:
                if neighbor not in oldToNew:
                    oldToNew[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)

                copy.neighbors.append(oldToNew[neighbor])                

        return oldToNew[node]
