class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = float('inf')

    def push(self, value: int) -> None:
        if self.stack == []:
            self.stack.append([value, value])
            self.minVal = value 
        else:
            self.stack.append([value, min(value, self.minVal)])
            if self.minVal > value:
                self.minVal = value 

    def pop(self) -> None:
        self.stack.pop()
        if self.stack:
            self.minVal = self.stack[-1][1]        

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.minVal


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()