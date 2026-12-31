class Solution:
    def checkValidString(self, s: str) -> bool:
        minLeft = 0 
        maxLeft = 0
        for i in range(len(s)):
            if s[i] == "(":
                minLeft += 1 
                maxLeft += 1
            elif s[i] == ")":
                minLeft -= 1 
                maxLeft -= 1 
            else:
                minLeft -= 1 
                maxLeft += 1 
            if minLeft < 0:
                minLeft = 0 
            if maxLeft < 0:
                return False 
        return 0 in range(minLeft, maxLeft + 1)