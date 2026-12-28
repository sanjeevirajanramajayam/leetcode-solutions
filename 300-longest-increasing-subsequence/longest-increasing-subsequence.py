class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [0 for i in range(len(nums))]

        for i in range(len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        # print(dp)
        return max(dp) + 1