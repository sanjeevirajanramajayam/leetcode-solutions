class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        uset = set(nums)
        candidates = []
        for num in (uset):
            if num - 1 not in uset:
                candidates.append(num)
        maxi = 0
        # print(candidates)
        for num in candidates:
            cnt = 1 
            curr = num 
            while curr + 1 in uset:
                curr += 1
                cnt += 1 
            maxi = max(maxi, cnt)
        return maxi