class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left = 0                     # Finger at the start (smallest number)
        right = len(numbers) - 1   # Finger at the end (largest number)
        
        while left < right:
            total = numbers[left] + numbers[right]
            
            if total == target:
                return [left + 1, right + 1]   # Found! (+1 because problem starts counting at 1)
            
            if total < target:
                left = left + 1    # Total is too small -> move left finger right for a bigger number
            else:
                right = right - 1                         

        