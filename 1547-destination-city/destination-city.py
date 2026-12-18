class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        q=[paths[0][0]]
        v={paths[0][0]}
        q.append(paths[0][0])
        v.add(paths[0][0])
        while q:
            data=q.pop(0)
            for u,v1 in paths:
                if u==data:
                    if v1 not in v:
                        q.append(v1)
                        v.add(v1)
        return data 