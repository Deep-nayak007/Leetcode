class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        x = sorted(nums)
        for i in range(len(x)-1):
            if(x[i] == x[i+1]):
                return True

        return False        


        