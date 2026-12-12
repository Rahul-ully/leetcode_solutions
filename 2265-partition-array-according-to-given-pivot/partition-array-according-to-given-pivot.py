class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        smaller=[]
        equal=[]
        larger=[]
        for i in nums:
            if i<pivot:
                smaller.append(i)
            elif i==pivot:
                equal.append(i)
            else:
                larger.append(i)
        return smaller+equal+larger