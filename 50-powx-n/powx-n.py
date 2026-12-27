class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        def fn(base, exp):
            if exp == 1:
                return base
            if exp % 2 == 0:
                return fn(base * base, exp // 2) 
            else:
                return base * fn(base * base, exp // 2)
        neg = False 
        if n < 0:
            neg = True 
            n = -n 
        if neg:
            return 1 / fn(x, n)
        return fn(x, n)