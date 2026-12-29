class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        def pCheck(pre, curr):
            if len(curr) != len(pre) + 1:
                return False
            i = 0
            skipped = False 
            j = 0
            # print("check", pre, curr)
            while i < len(curr) and j < len(pre):
                if curr[i] == pre[j]:
                    j += 1
                    i += 1
                else:
                    i += 1 
                # print(i, j)
            return j >= len(pre)
        
        # print(pCheck("a", "ab"))
        # print(pCheck("a", "b"))
        dp = [1 for i in range(len(words))]
        words.sort(key=lambda x: len(x))
        for i in range(len(words)):
            for j in range(0, i):
                # print(words[j], words[i], pCheck(words[j], words[i]))
                if pCheck(words[j], words[i]):
                    dp[i] = max(dp[i], dp[j] + 1)
        # print(dp)
        return max(dp)
