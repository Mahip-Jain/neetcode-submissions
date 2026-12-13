class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0 for i in range(len(temperatures))]
        stack = []
        for i in range(len(temperatures)):
            if i == 0:
                stack.append(i)
                continue
            while stack and temperatures[i] > temperatures[stack[-1]]:
                results[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        for i in stack:
            results[i] = 0
            
        return results

