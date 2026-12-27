class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []
        def fn(open, close, s):
            nonlocal ans 
            if len(s) == 2 * n:
                ans.append(s[:])
            if open > 0:
                fn(open - 1, close, s + "(")
            
            if close > open:
                fn(open, close - 1, s + ")")
        fn(n, n, "")
        return ans