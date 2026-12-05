class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @cache
        def fn(i, j):
            if j < 0:
                return i < 0

            if i < 0:
                if p[j] == '*':
                    return fn(i, j - 2)
                return False
            if j - 1 >= 0 and p[j] == '*' and p[j - 1] == '.':
                return fn(i - 1, j) or fn(i, j - 2)
            if j - 1 >= 0 and p[j] == '*' and p[j - 1] == s[i]:
                return fn(i - 1, j) or fn(i, j - 2)
            if j - 1 >= 0 and p[j] == '*':
                return fn(i, j - 2)
            if s[i] == p[j]:
                return fn(i - 1 , j - 1)
            if p[j] == '.':
                return fn(i - 1, j - 1)


            return False
        return fn(len(s) - 1, len(p) - 1)
