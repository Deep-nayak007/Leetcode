class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        z = []
        x = 0
        for i in range(len(nums)):
            x = x + nums[i]
            z.append(x)
        return z    