class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph={}
        indeg=[0]*numCourses
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
            indeg[u]+=1
        q=[]      
        for i in range(numCourses):
            if indeg[i]==0:
                q.append(i)
        c=0
        while q:
            data=q.pop(0)
            c+=1
            for nei in graph[data]:
                indeg[nei]-=1
                if indeg[nei]==0:
                    q.append(nei)
        return c==numCourses