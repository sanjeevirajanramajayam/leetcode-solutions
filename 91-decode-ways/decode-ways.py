class Solution:
    def numDecodings(self, s: str) -> int:
        @cache
        def fn(i):
            if i > len(s):
                return 0
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0 
            
            ways = fn(i + 1)
            if int(s[i:i+2]) <= 26:
                ways += fn(i + 2)
            return ways 
        return fn(0)