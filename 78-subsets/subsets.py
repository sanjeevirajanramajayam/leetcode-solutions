class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def fn(i, arr):
            nonlocal ans 
            if i == len(nums):
                ans.append(arr[:])
                return 
            fn(i + 1, arr + [nums[i]])
            fn(i + 1, arr)

        fn(0, [])
        return ans