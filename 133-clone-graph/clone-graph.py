
from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        q = [node]
        visited = {}
        visited[node] = Node(node.val)
        while q:
            data = q.pop(0)
            for nei in data.neighbors:
                if nei not in visited:
                    visited[nei] = Node(nei.val)
                    q.append(nei)
                visited[data].neighbors.append(visited[nei])
        return visited[node]
