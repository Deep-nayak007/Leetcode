class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_price = float('inf')  # Lowest buy price seen so far
        max_profit = 0            # Best profit seen so far
        
        for price in prices:
            if price < min_price:
                min_price = price                 # Update cheapest day to buy
            elif price - min_price > max_profit:
                max_profit = price - min_price    # Selling today beats our best profit
                
        return max_profit                            