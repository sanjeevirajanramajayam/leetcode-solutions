class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        aLastSeen = -1
        bLastSeen = -1 
        cLastSeen = -1 
        ans = 0
        for i in range(len(s)):
            if s[i] == 'a' :
                aLastSeen = i
            if s[i] == 'b' :
                bLastSeen = i 
            if s[i] == 'c' :
                cLastSeen = i
            if aLastSeen != -1 and bLastSeen != -1 and cLastSeen != -1:
                ans += min(aLastSeen, bLastSeen, cLastSeen) + 1
        return ans