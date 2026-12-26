class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = []
        n = len(nums)
        @cache
        def fn(i):
            if i >= n:
                return 0
            take = 0
            not_take = 0
        
            take = nums[i] + fn(i + 2)
            not_take = fn(i + 1)
            return max(take, not_take)
        return fn(0)