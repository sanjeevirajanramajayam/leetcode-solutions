class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for i in range(len(asteroids)):
            while stack and stack[-1] > 0 and asteroids[i] < 0 and -asteroids[i] > stack[-1]:
                stack.pop()
            if stack and asteroids[i] < 0 and stack[-1] > 0 and stack[-1] > -asteroids[i]:
                continue 
            elif stack and asteroids[i] < 0 and stack[-1] > 0 and stack[-1] == -asteroids[i]:
                stack.pop()
                continue
            stack.append(asteroids[i]) 
        return stack