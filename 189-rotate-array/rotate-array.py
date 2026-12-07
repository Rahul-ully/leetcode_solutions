from collections import deque
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums.reverse()
        k=k%len(nums)
        q=deque(nums)
        for i in range(k):
            q.append(q.popleft())
        q.reverse()
        nums[:]=q