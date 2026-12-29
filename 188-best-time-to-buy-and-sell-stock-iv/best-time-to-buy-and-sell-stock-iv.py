class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        @cache
        def fn(ind, holding, cnt):
            # print(ind, holding)

            if ind == len(prices):
                return 0 
            
            if cnt == k:
                return 0
            
            if holding:
                take = prices[ind] + fn(ind + 1, not holding, cnt + 1)
            else:
                take = -prices[ind] + fn(ind + 1, not holding, cnt)
            not_take = fn(ind + 1, holding, cnt)

            return max(take, not_take)

        return fn(0, False, 0)