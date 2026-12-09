class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        new_nums = sorted(nums) 
        ans = 0
        l = 0
        r = -1
        for i in range(len(nums)):
            # print(nums[i], new_nums[i])
            if nums[i] != new_nums[i]:
                l = i
                break
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] != new_nums[i]:
                r = i
                break
        # print(nums)
        # print(new_nums)
        # print(l, r)
        return r - l + 1