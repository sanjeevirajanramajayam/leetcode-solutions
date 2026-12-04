class Solution:
    def numDecodings(self, s: str) -> int:
        alpha = [str(i) for i in range(1, 27)]
        alpha = set(alpha)
        @cache
        def fn(i, t):
            # print(i, t)
            # print(t)
            if i == len(s):
                if t == "":
                    return 0
                return 1
            t += s[i]
            # print(i, t)
            if t in alpha:
                split = fn(i + 1, "")
                not_split = fn(i + 1, t)
                return split + not_split
            else:
                return 0
        return fn(0, "")
