class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        x=[]
        left=0
        c=0
        for right in range(len(s)):
            x.append(s[right])
            if len(x)==3:
                if len(set(x))==3:
                    c+=1
                x.pop(0)
        return c

