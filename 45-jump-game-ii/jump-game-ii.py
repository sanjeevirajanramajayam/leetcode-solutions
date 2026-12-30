class Solution:
    def jump(self, nums: list[int]) -> int:
        l = 0 
        r = 0 
        jumps = 0
        while r < len(nums) - 1:
            maxi = r
            for k in range(l, r + 1):
                maxi = max(k + nums[k], maxi)
            # print(maxi)
            l = r + 1 
            r = maxi
            jumps += 1 
        return jumps