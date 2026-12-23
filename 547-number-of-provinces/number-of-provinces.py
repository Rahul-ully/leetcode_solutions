class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=set()
        c=0
        def dfs(node):
            visited.add(node)
            for nei in range(n):
                if isConnected[node][nei]==1 and  nei not in visited:
                    dfs(nei)
        for i in range(n):
            if i not in visited:
                c+=1
                dfs(i)
        return c
            