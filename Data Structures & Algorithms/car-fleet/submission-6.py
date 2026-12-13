class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos, speed = zip(*sorted(zip(position, speed)))
        pos = list(pos)
        speed = list(speed)
        for i in reversed(range(1, len(position))):
            # intersection point
            if (speed[i] != speed[i-1] and pos[i] + speed[i] * ((pos[i] - pos[i-1])/(speed[i-1] - speed[i])) <= target and ((pos[i] - pos[i-1])/(speed[i-1] - speed[i])) > 0):
                if speed[i] < speed[i-1]:
                    pos[i-1] = pos[i]
                    speed[i-1] = speed[i]
                else:
                    pos[i] = pos[i-1]
                    speed[i] = speed[i-1]
        return len(set(pos))


