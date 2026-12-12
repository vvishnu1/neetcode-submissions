class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        max_P = 0 # Initialize max profit to 0

        # R is our sell, and L is our buy. We keep moving our sell to see when we get a max profit.

        while r < len(prices):
            profit = prices[r] - prices[l]
            max_P = max(max_P, profit)
            if prices[l] > prices[r]:
                l = r
            
            r += 1

        
        return max_P


        

        