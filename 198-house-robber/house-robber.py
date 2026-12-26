class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0 for i in range(n + 2)]
        for i in range(n - 1, -1, -1):

            take = 0
            not_take = 0
        
            take = nums[i] + dp[i + 2]
            not_take = dp[i + 1]
            dp[i] = max(take, not_take)
        return dp[0]