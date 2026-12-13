class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        cars.sort()
        for i in reversed(range(1, len(cars))):
            a = cars[i-1]
            b = cars[i]
            ta = (target - a[0]) / a[1]
            tb = (target - b[0]) / b[1]
            if ta <= tb:
                cars.pop(i-1)
        return len(cars)
            
            
            
