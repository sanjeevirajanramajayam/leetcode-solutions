class Solution:
    def largestRectangleArea(self, h: list[int]) -> int:
        pse = [0 for i in range(len(h))]
        nse = [0 for i in range(len(h))]

        stack = []
        for i in range(len(h)):
            while stack and h[stack[-1]] >= h[i]:
                stack.pop()
            if stack:
                pse[i] = stack[-1]
            else:
                pse[i] = -1 
            stack.append(i)

        stack = []
        for i in range(len(h) - 1, -1, -1):
            while stack and h[stack[-1]] > h[i]:
                stack.pop()
            if stack:
                nse[i] = stack[-1]
            else:
                nse[i] = len(h) 
            stack.append(i)
        maxi = 0
        # print(nse, pse)
        for i in range(len(h)):
            maxi = max(maxi,  h[i] * (nse[i] - pse[i] - 1))
        return maxi