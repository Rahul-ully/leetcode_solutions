class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        g = {}
        for i in range(n):
            g[i] = []
        for u, v in edges:
            g[u].append(v)
        indegree = [0] * n
        for i in range(n):
            for j in g[i]:
                indegree[j] += 1
        ans = []
        for i in range(n):
            if indegree[i] == 0:
                ans.append(i)
        return ans