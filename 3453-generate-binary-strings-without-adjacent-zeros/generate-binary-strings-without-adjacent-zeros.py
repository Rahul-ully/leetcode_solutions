class Solution:
    def validStrings(self, n: int) -> List[str]:
        ans=[]
        s=""
        def generate(n,s):
            if len(s)==n:
                ans.append(s)
                return
            if len(s)==0 or s[-1]!="0":
                generate(n,s+"0")
            generate(n,s+"1")
        generate(n,s)
        return ans

