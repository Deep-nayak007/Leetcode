class Solution(object):
    def sortedSquares(self, nums):
        x = []
        for i in range(len(nums)):
            x.append(nums[i] * nums[i])
        y = sorted(x)   # <-- Must line up with 'for', NOT inside it!
        return y