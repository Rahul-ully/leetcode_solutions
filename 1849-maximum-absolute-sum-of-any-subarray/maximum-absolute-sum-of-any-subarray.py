class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        currmax = maxsum = 0
        currmin = minsum = 0
        for i in nums:
            currmax = max(0, currmax + i)
            maxsum = max(maxsum, currmax)
            currmin = min(0, currmin + i)
            minsum = min(minsum, currmin)
        return max(maxsum, abs(minsum))