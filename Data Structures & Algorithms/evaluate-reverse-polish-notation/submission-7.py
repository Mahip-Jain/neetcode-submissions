class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # reverse polish notation
        stack = []
        operators = ["-", "+", "*", "/"]
        for n in tokens:
            if n not in operators:
                stack.append(int(n))
            else:
                x = int(stack.pop())
                y = int(stack.pop())
                if n == "-":    
                    stack.append(y - x)
                if n == "+":
                    stack.append(y + x)
                if n == "*":
                    stack.append(y * x)
                if n == "/":
                    stack.append(int(y / x))
        return stack.pop()