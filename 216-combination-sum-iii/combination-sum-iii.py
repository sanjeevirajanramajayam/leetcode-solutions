class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        visited = set()
        ans = []
        def fn(start, taken, currSum, arr):
            nonlocal ans
            if taken == k:
                if currSum == n:
                    ans.append(arr)
                return 
            for i in range(start, 10):
                if i not in visited:
                    visited.add(i)
                    fn(i, taken + 1, currSum + i, arr + [i])
                    visited.remove(i)

        fn(1, 0, 0, [])
        return ans