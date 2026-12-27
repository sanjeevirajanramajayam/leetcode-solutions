class Solution:
    def countGoodNumbers(self, n: int) -> int:
        MOD = 10 ** 9 + 7
        def pow(x, n):
            def fn(base, exp):
                if exp == 0:
                    return 1
                if exp == 1:
                    return base % MOD
                if exp % 2 == 0:
                    return fn((base * base) % MOD, exp // 2) 
                else:
                    return base * fn((base * base) % MOD, exp // 2)
            return fn(x, n)
        
        if n % 2 == 0:
            return pow(5, n//2) * pow(4, n//2) % (10 ** 9 + 7)
        else:
            return pow(5, n//2 + 1) * pow(4, n//2) % (10 ** 9 + 7)