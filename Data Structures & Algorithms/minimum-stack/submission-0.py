class MinStack:
    def __init__(self):
        self.smallest = []
        self.stack = []

    def push(self, val: int) -> None:
        if self.smallest == []:
            self.smallest.append(val)
        elif val <= self.smallest[-1]:
            self.smallest.append(val)
        self.stack.append(val)
        

    def pop(self) -> None:
        if self.stack[-1] == self.smallest[-1]:
            self.smallest.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.smallest[-1]


