class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        diffmap = [{} for i in range(len(nums))]
        ans = 0
        for i in range(len(nums)):
            for j in range(0, i):
                diff = nums[i] - nums[j]
                diffmap[i][diff] = max(diffmap[i].get(diff, 0), diffmap[j].get(diff, 0) + 1)
                # print(diffmap[i])
                ans = max(diffmap[i][diff], ans)
        # print(diffmap)
        return ans + 1
