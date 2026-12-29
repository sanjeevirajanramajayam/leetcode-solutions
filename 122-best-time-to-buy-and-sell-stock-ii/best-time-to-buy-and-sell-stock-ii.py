class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        @cache
        def fn(ind, holding):
            # print(ind, holding)
            if ind == len(prices):
                return 0 
            
            if holding:
                take = prices[ind] + fn(ind + 1, not holding)
            else:
                take = -prices[ind] + fn(ind + 1, not holding)
            not_take = fn(ind + 1, holding)

            return max(take, not_take)

        return fn(0, False)