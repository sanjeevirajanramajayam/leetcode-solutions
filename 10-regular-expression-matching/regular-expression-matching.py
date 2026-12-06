class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        
        def fn(i, j):
            if i < 0:
                for k in range(j, -1, -1):
                    if p[k] == '*':
                        return fn(i, j - 2)
                    return False
            if j < 0:
                return i < 0
            if j - 1 >= 0 and p[j] == '*' and (p[j - 1] == s[i] or p[j - 1] == '.'):
                return fn(i - 1, j) or fn(i, j - 2)
            elif p[j] == '*':
                return fn(i, j - 2)
            elif s[i] == p[j] or p[j] == '.':
                return fn(i - 1, j - 1)
            return False
        return fn(len(s) - 1, len(p) - 1)