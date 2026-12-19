class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        x=""
        for i in words:
            x+=i
            if s==x:
                return True
        return False
        