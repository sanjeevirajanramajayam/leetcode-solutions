class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        n = len(nums)
        @cache
        def fn(start, end):
            if start >= end:
                return 0
            
            take  = nums[start] + fn(start + 2, end)
            not_take = fn(start + 1, end)

            return max(take, not_take)
        
        return max(fn(0, n - 1), fn(1, n))