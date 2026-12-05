class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        stack = deque([])
        ans = []
        for r in range(len(nums)):
            while stack and nums[stack[-1]] <= nums[r]:
                stack.pop()
            
            while stack and stack[0] <= r - k:
                stack.popleft()

            stack.append(r)
            if r - k >= -1:
                ans.append(nums[stack[0]])
            # print(r, stack)
        return ans