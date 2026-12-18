class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        hold = -prices[0]
        sold = float('-inf')
        reset = 0
        for price in prices[1:]:
            hold, sold, reset = max(hold, reset - price), hold + price, max(reset, sold)
        return max(sold, reset)