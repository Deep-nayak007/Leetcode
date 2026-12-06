class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x = []
        for i in range(len(nums)):
            x.append(nums[i] * nums[i])
        y = sorted(x)
        return y    

        