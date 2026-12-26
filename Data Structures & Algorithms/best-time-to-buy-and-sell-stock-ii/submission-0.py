class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_ = prices[0]
        pro = 0
        profit = 0
        for num in prices:
            min_ = min(min_, num)
            pro = max(pro, num-min_)
            if pro > 0:
                profit += pro
                min_ = num
                pro = 0
        return profit