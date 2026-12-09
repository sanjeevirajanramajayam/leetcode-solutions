class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @cache
        def fn(i, j):
            if j < 0:
                return i < 0

            if i < 0:
                if p[j] != '*':
                    return False 
                return fn(i, j - 2)

            if p[j] == '*' and (p[j - 1] == s[i] or p[j - 1] == '.'): 
                return fn(i - 1, j) or fn(i, j - 2)
            elif p[j] == '*':
                return fn(i, j - 2)
            elif s[i] == p[j] or p[j] == '.':
                return fn(i - 1, j - 1)
            return False
        return fn(len(s) - 1, len(p) - 1)