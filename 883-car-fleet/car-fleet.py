class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        stack = []
        arr = [[pos, speed] for speed, pos in zip(speed, position)]
        arr = sorted(arr)[::-1]
        # print(arr)
        for pos, speed in arr: 
            if stack and ((target - pos) / speed) <= stack[-1]:
                continue
            stack.append((target - pos) / speed)
        return len(stack)