class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hash = {0 : 1}
        ans = 0
        currSum = 0 
        for r in range(len(nums)):
            currSum += nums[r]
            if currSum - k in hash:
                ans += hash[currSum - k] 
                
            hash[currSum] = hash.get(currSum, 0) + 1

            # print(hash, ans)
        return ans