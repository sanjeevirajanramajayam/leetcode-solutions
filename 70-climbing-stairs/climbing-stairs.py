class Solution:
    def climbStairs(self, n: int) -> int:
        @cache
        def fn(n):
            if n == 0:
                return 1
            if n == 1:
                return 1
            return fn(n - 1) + fn( n - 2 )
        return fn(n)