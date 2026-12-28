class Solution:
    def shortestCommonSupersequence(self, text1: str, text2: str) -> str:
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]

        for i in range(1, len(text1) + 1):
            for j in range(1, len(text2) + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        print("      " + "  ".join(text2))
        newText1 = " " + text1 
        for x in range(len(dp)):
            print(newText1[x], dp[x])
        r = len(text1) 
        c = len(text2)
        s = ""
        while r > 0 and c > 0:
            print(r, c, s)
            if text1[r - 1] == text2[c - 1]:
                s += text1[r - 1]
                r -= 1
                c -= 1 
            else:
                if dp[r - 1][c] > dp[r][c - 1]:
                    s += text1[r - 1]
                    r -= 1 
                else:
                    s += text2[c - 1]
                    c -= 1 
        # print(r, c, s)
        while r > 0:
            s += text1[r - 1]
            r -= 1
        while c > 0:
            s += text2[c - 1]
            c -= 1
        return s[::-1]