class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        @cache
        def fn(ind):
            if ind == len(arr):
                return 0
            currMax = float('-inf')
            maxi = float('-inf')
            for j in range(ind, min(len(arr), ind + k)):
                currMax = max(currMax, arr[j])
                # print(arr[ind:j + 1], (j - ind + 1) * currMax, fn(j + 1))
                maxi = max(maxi, (j - ind + 1) * currMax + fn(j + 1))
            return maxi

        return fn(0)