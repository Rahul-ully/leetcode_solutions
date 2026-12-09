class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        x=""
        maxlen=0
        for i in s:
            if i not in x:
                x+=i
            else:
                x=x[x.index(i)+1:]
                x+=i
            maxlen=max(maxlen,len(x))
        return maxlen

