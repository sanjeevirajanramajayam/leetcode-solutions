class Solution:
    def combinationSum2(self, nums: list[int], target: int) -> list[list[int]]:
        ans = []
        nums.sort()
        def fn(i, currSum, arr):
            nonlocal ans
            if i == len(nums):
                if currSum == target:
                    ans.append(arr)
                return
            
            if nums[i] <= target - currSum:
                fn(i + 1, currSum + nums[i], arr + [nums[i]])
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            fn(i + 1, currSum, arr)
        
        fn(0, 0 ,[])
        return ans
            