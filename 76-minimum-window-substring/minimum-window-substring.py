class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tempd = {}
        cnt = 0
        for ch in t:
            tempd[ch] = tempd.get(ch, 0) - 1
        # print(tempd)
        ans = float('inf')
        l = 0
        start = -1
        chk = len(set(t))
        for r in range(len(s)):
            tempd[s[r]] = tempd.get(s[r], 0) + 1 

            if tempd[s[r]] == 0:
                cnt += 1 
            # print(l, r, tempd, s[l:r+1], ans, start, cnt)
            while cnt == chk:
                if (r - l + 1) < ans:
                    start = l
                    ans = min(ans, r - l + 1)
                tempd[s[l]] -= 1 
                if tempd[s[l]] < 0:
                    cnt -= 1 
                l += 1
        if start == -1:
            return ""
        return s[start:start + ans]
