class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        cars.sort()
        stack = []
        for i in reversed(range(len(cars))):
            stack.append((target - cars[i][0]) / cars[i][1])
            if len(stack) > 1 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)
                
            
            
            
