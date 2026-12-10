class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window=sum(nums[:k])
        maxsum=window
        for i in range(k,len(nums)):
            window=window-nums[i-k]+nums[i]
            maxsum=max(maxsum,window)
        x=maxsum/k
        return x
        