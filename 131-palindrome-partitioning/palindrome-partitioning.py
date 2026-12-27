class Solution:
    def partition(self, s: str) -> list[list[str]]:
        ans = []
        def fn(start, curr):
            if start == len(s):
                ans.append(curr)
                return
            for j in range(start, len(s)):
                if s[start:j + 1] == s[start:j + 1][::-1]:
                    fn(j + 1, curr + [s[start:j + 1]])
        fn(0, [])
        return ans