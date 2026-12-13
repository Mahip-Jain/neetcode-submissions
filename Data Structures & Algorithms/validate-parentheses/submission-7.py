class Solution:
    def isValid(self, s: str) -> bool:
        # string s, (){}[]
        # s is valid only if every open bracket is closed by same close bracket
        # open brackets are closed in the correct order
        # every close bracket has a corresponding open bracket of the same type
        stack = []

        opentoclose = {
            "{": "}",
            "[": "]",
            "(": ")"
        }
        for c in s:
            if c in opentoclose:
                stack.append(c)
            elif stack == [] or c != opentoclose[stack.pop()]:
                return False
        return stack == []