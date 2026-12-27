class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        def fn(i, currSum, arr):
            nonlocal ans
            if i == len(candidates):
                return
            if currSum > target:
                return 
            if currSum == target:
                ans.append(arr)
                return
            
            fn(i, currSum + candidates[i], arr + [candidates[i]])
            fn(i + 1, currSum, arr)

        fn(0, 0, [])
        return ans