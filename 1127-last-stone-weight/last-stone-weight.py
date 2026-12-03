class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        for i in range(len(stones)):
            if(len(stones)<= 1 ):
                break
            stones.sort()
            x = stones[-1]
            y = stones[-2]
            stones = stones[:-2]
            if(x!=y):
                stones.append(x-y)
        if len(stones) == 1:
            return stones[0]
        return 0         