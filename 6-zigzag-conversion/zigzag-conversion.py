class Solution:
    def convert(self, s: str, n: int) -> str:
        ind = 0
        mat = [[] for i in range(n)]
        while ind < len(s):
            for i in range(n):
                if ind < len(s):
                    mat[i].append(s[ind])
                ind += 1
            j = i - 1
            while j > 0:
                if ind < len(s):
                    mat[j].append(s[ind])
                j -= 1 
                ind += 1

        ans = ""
        for x in mat:
            ans += "".join(x)
        return ans