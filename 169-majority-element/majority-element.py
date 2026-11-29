class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        x = sorted(nums)
        return x[len(x) // 2]     


        