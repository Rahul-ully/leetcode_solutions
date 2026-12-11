class Solution:
    def decodeString(self, s: str) -> str:
        nstack=[]
        ostack=[]
        num=0
        curr=""
        for i in s:
            if i.isdigit():
                num=num*10+int(i)
            elif i=='[':
                nstack.append(num)
                ostack.append(curr)
                num=0
                curr=""
            elif i==']':
                x=nstack.pop()
                prev=ostack.pop()
                curr=prev+curr*x
            else:
                curr+=i
        return curr
