class Solution:
    def trap(self, nums: list[int]) -> int:
        prefixMax = [0] 
        suffixMax = [0]
        for i in range(len(nums)):
            prefixMax.append(max(prefixMax[-1], nums[i]))
        # print(prefixMax)
        for i in range(len(nums) - 1, -1, -1):
            suffixMax.append(max(suffixMax[-1], nums[i]))
        suffixMax = suffixMax[::-1]
        # print(suffixMax)

        ans = 0 

        for i in range(len(nums)):
            if prefixMax[i] > nums[i] and suffixMax[i] > nums[i]:
                ans += min(prefixMax[i], suffixMax[i]) - nums[i]
        return ans