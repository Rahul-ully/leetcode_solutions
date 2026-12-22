class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        vis = [False] * n
        dist = [float('inf')] * n
        c = 0
        dist[0] = 0
        while sum(vis) < n:
            minimum = float('inf')
            for u in range(n):
                if not vis[u] and dist[u] < minimum:
                    minimum = dist[u]
                    destination = u
            vis[destination] = True
            c += minimum
            for v in range(n):
                if not vis[v]:
                    x1, y1 = points[destination]
                    x2, y2 = points[v]
                    d = abs(x1 - x2) + abs(y1 - y2)
                    if d < dist[v]:
                        dist[v] = d
        return c