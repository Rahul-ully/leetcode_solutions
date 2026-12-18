class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph={i:[] for i in range(n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        q=[source]
        v={source}
        while q:
            data=q.pop(0)
            if data==destination:
                return True
            for i in graph[data]:
                if i not in v:
                    q.append(i)
                    v.add(i)
        return False
        