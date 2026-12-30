class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def atMost(k):
            if k < 0:
                return 0
            ans = 0
            l = 0
            oddCount = 0 
            for r in range(len(nums)):
                if nums[r] % 2 == 1:
                    oddCount += 1 
                
                while oddCount > k:
                    if nums[l] % 2 == 1:
                        oddCount -= 1
                    l += 1
                if oddCount <= k:
                    ans += r - l + 1 
            return ans
        return atMost(k) - atMost(k - 1)