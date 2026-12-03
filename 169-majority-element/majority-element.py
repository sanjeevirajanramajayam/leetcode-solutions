class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        el = -1
        cnt = 0
        for i in range(len(nums)):
            if el == -1:
                el = nums[i]
                cnt = 1 
            elif el == nums[i]:
                cnt += 1 
            elif el != nums[i]:
                cnt -= 1 
            
            if cnt == 0:
                el = -1 
        return el