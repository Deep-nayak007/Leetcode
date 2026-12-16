class Solution(object):
    def convertToTitle(self, columnNumber):
        """
        :type columnNumber: int
        :rtype: str
        """
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        result = ""

        while columnNumber > 0:
            columnNumber = columnNumber - 1
            remaining = columnNumber % 26
            result = letters[remaining] + result 
            columnNumber = columnNumber // 26
        return result     
        