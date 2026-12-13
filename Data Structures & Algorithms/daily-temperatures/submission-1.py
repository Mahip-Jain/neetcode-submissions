class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        for i in range(len(temperatures)):
            while stack != [] and temperatures[i] > temperatures[stack[-1]]:
                temperatures[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        for i in stack:
            temperatures[i] = 0
        return temperatures
            
        