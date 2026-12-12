class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)
        currmax = maxsum = nums[0]
        currmin = minsum = nums[0]
        for i in nums[1:]:
            currmax = max(i, currmax + i)
            maxsum = max(maxsum, currmax)
            currmin = min(i, currmin + i)
            minsum = min(minsum, currmin)
        if maxsum < 0:
            return maxsum
        return max(maxsum, total - minsum)