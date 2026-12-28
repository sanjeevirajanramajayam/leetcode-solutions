class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        dqMax = deque([])
        dqMin = deque([])
        ans = 0
        l = 0 
        for r in range(len(nums)):
            while dqMax and nums[dqMax[-1]] < nums[r]:
                dqMax.pop()
            while dqMin and nums[dqMin[-1]] > nums[r]:
                dqMin.pop()
            dqMax.append(r)
            dqMin.append(r)
            diff = abs(nums[dqMax[0]] - nums[dqMin[0]])
            # print(diff, nums[l:r+1])
            while diff > limit:
                l += 1
                while dqMax and dqMax[0] < l:
                    dqMax.popleft()
                while dqMin and dqMin[0] < l:
                    dqMin.popleft()
                diff = abs(nums[dqMax[0]] - nums[dqMin[0]])
            # print(dqMax)
            # print(dqMin)
            ans = max(ans, r - l + 1)
        return ans

        # print(dqMax)
        # print(dqMin)