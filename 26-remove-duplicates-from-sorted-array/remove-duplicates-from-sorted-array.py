class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        a=[]
        for i in nums:
            if i not in a:
                a.append(i)
        nums[:]=a
        return len(a)