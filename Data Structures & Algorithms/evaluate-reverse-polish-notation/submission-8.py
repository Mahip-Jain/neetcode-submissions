class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # reverse polish notation
        stack = []
        operators = {"-", "+", "*", "/"}
        for n in tokens:
            if n not in operators:
                stack.append(int(n))
            else:
                x = stack.pop()
                y = stack.pop()
                if n == "-":    
                    stack.append(y - x)
                elif n == "+":
                    stack.append(y + x)
                elif n == "*":
                    stack.append(y * x)
                elif n == "/":
                    stack.append(int(y / x))
        return stack.pop()