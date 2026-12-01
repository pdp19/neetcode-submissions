class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_ = prices[0]
        max_ = 0
        for num in prices:
            min_ = min(min_, num)
            max_ = max(max_, num-min_)
        return max_
        # min_price = float('inf')
        # max_profit = 0

        # for price in prices:
        #     min_price = min(min_price, price)
        #     max_profit = max(max_profit, price - min_price)

        # return max_profit

        