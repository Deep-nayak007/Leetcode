class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        for round in range(100):
            x = str(n)
            z = 0
            for i in range(len(x)):
                y = int(x[i]) * int (x[i])
                z = z + y
            if (z == 1):
                return True 
            n = z
        return False        