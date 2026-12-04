class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        def rev(l, r):
            return s[l+1:r+1] == s[l+1:r+1][::-1] or s[l:r] == s[l:r][::-1]
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1 
            else:
                # print(s[l:r+1], s[l+1:r+1], s[l:r])
                # break
                return s[l + 1:r+1] == s[l + 1:r+1][::-1] or s[l:r] == s[l:r][::-1]
        return True