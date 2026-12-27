class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        @cache
        def fn(i, curr):
            # print(i, curr)
            if i == len(s):
                if curr in wordDict:
                    return True
                return False
            if curr in wordDict:
                if fn(i + 1, s[i]) is True:
                    return True 
            # print(i)
            if fn(i + 1, curr + s[i]):
                return True 
            return False
            
        return fn(0, "")
            
