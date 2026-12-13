class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos, speed = zip(*sorted(zip(position, speed)))
        pos = list(pos)
        speed = list(speed)
        for i in reversed(range(1, len(position))):
            t1 = (target - pos[i]) / speed[i]
            t2 = (target - pos[i - 1]) / speed[i - 1]
            if t2 <= t1:
                pos[i-1] = pos[i]
                speed[i-1] = speed[i]
        return len(set(pos))


