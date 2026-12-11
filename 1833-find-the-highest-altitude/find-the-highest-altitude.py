class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        x = 0
        y = 0
        for i in range(len(gain)):
            x = x + gain[i]
            y = max(x , y)
        return y    

        