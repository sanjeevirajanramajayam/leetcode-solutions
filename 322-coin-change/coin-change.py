class Solution:
    def coinChange(self, nums: list[int], amount: int) -> int:
        @cache
        def fn(ind, target):
            # print(ind, target)
            if ind == 0:
                if target % nums[0] == 0: 
                    return target // nums[0] 
                else:
                    return float('inf')
            take = float('inf')
            if nums[ind] <= target:
                take = 1 + fn(ind, target - nums[ind])
            not_take = fn(ind - 1, target)
            # print(ind, target, take, not_take)
            return min(take, not_take)
        

        if fn(len(nums) - 1, amount) == float('inf'):
            return -1 
        return fn(len(nums) - 1, amount)
                    