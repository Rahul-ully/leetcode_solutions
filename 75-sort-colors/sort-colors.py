class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        x=[0]*3
        for i in range(0,len(nums)):
            x[nums[i]]+=1
        j=0
        for i in range(0,len(x)):
            while x[i]>0:
                nums[j]=i
                j+=1
                x[i]-=1