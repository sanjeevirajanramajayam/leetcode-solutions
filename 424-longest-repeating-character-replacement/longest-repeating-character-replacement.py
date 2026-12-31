class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxFreq = 0
        hashmap = {}
        ans = 0
        for r in range(len(s)):
            hashmap[s[r]] = hashmap.get(s[r], 0) + 1 
            maxFreq = max(maxFreq, hashmap[s[r]])
            while maxFreq + k < (r - l + 1):
                hashmap[s[l]] -= 1
                l += 1
            if maxFreq + k >= (r - l + 1):
                ans = max(ans, r - l + 1)
        return ans