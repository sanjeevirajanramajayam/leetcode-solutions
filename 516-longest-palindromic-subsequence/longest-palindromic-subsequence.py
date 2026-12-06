class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        srev = s[::-1]
        @cache
        def fn(i, j):
            if i < 0 or j < 0:
                return 0
            if s[i] == srev[j]:
                return 1 + fn(i - 1, j - 1)
            else:
                return max(fn(i - 1, j), fn(i, j - 1))
        
        return fn(len(s) - 1, len(s) - 1)