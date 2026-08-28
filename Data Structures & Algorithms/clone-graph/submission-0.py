"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        original2copy = {}

        def dfs(node: Optional['Node'])->None:
            if not node:
                return None

            copy = Node(node.val,[])
            original2copy[node] = copy

            for neighbor in node.neighbors:
                if neighbor in original2copy:
                    copy.neighbors.append(original2copy[neighbor])
                    continue

                dfs(neighbor)
                copy.neighbors.append(original2copy[neighbor])

        dfs(node)

        return original2copy[node]