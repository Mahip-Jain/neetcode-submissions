class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos, speed = zip(*sorted(zip(position, speed)))
        pos = list(pos)
        speed = list(speed)
        for i in reversed(range(1, len(position))):
            if (speed[i] != speed[i-1]): 
                t = ((pos[i] - pos[i-1])/(speed[i-1] - speed[i]))
                if pos[i] + speed[i] * t <= target and t > 0:
                    pos[i-1] = pos[i]
                    speed[i-1] = speed[i]
        return len(set(pos))


