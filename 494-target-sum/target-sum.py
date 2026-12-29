class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        @cache
        def fn(ind, target):
            if ind == 0:
                ans = 0
                if nums[0] == 0 and target == 0:
                    return 2
                if target == -nums[0]:
                    ans += 1 
                if target == nums[0]:
                    ans += 1
                return ans
            add = fn(ind - 1, target - nums[ind])
            sub = fn(ind - 1, target + nums[ind])

            return add + sub
        return fn(len(nums) - 1, target)
