class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        i = 0 
        ans = []
        while i < len(nums):
            while i < len(nums) and i > 0 and nums[i] == nums[i - 1] :
                i += 1
            j = i + 1 
            k = len(nums) - 1

            while j < k:
                csum = nums[i] + nums[j] + nums[k] 
                # print(i, j, k, csum)
                if csum == 0:
                    ans.append([nums[i], nums[j], nums[k]])
                    j += 1 
                    k -= 1
                elif csum > 0:
                    k -= 1 
                else:
                    j += 1
                while j < len(nums) and j > i + 1 and nums[j] == nums[j - 1]:
                    j += 1
                while k >= 0 and k < len(nums) - 1 and nums[k] == nums[k + 1] :
                    k -= 1
            i += 1
        return ans