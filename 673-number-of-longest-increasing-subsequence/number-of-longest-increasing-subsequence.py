class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        count = [1 for i in range(len(nums))]
        dp = [1 for i in range(len(nums))]

        for i in range(len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]: 
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        count[i] = count[j]
                    elif dp[j] + 1 == dp[i]:
                        count[i] += count[j]
        maxi = max(dp)

        nos = 0
        for i in range(len(nums)):
            if dp[i] == maxi:
                nos += count[i]
        return nos
