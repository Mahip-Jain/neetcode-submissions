class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            "}": "{",
            ")": "(",
            "]": "["
        }
        openbrackets = []
        for bracket in s:
            if bracket not in brackets:
                openbrackets.append(bracket)
            elif len(openbrackets) == 0 or brackets[bracket] != openbrackets.pop():
                return False
        if openbrackets == []:
            return True
        return False