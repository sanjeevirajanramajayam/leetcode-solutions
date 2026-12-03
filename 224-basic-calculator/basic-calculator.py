class Solution:
    def calculate(self, s: str) -> int:
        prevOp = 1
        currNum = 0
        result = 0
        s += '+'
        stack = []
        for i in range(len(s)):
            # print(s[i], result, stack)
            if s[i] == ' ':
                continue
            if s[i].isdigit():
                currNum *= 10
                currNum += int(s[i])
            elif s[i] == '+':
                result += (currNum * prevOp)
                prevOp = 1
                currNum = 0
            elif s[i] == '-':
                result += (currNum * prevOp)
                prevOp = -1 
                currNum = 0 
            elif s[i] == '(':
                # result += currNum * prevOp 
                stack.append(result)
                stack.append(prevOp)
                result = 0
                currNum = 0
                prevOp = 1
            elif s[i] == ')':
                result += prevOp * currNum
                sign = stack.pop()
                result *= sign 
                result += stack.pop()
                currNum = 0
                prevOp = 1
        return result