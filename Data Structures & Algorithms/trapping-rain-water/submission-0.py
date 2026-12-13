class Solution:
    def trap(self, height: List[int]) -> int:
        fill = [0 for i in range(len(height))]

        # forward pass
        l = 0
        r = l + 1
        while l < r and r < len(height):
            if height[r] >= height[l]:
                if r - l > 1:
                    for i in range(l + 1, r):
                        fill[i] = height[l]
                l = r
            r += 1
        
        # backward pass
        r = len(height) - 1
        l = r - 1
        while l < r and l >= 0:
            if height[l] >= height[r]:
                if r - l > 1:
                    for i in range(l + 1, r):
                        fill[i] = max(fill[i], height[r])
                r = l
            l -= 1
        for i in range(len(fill)):
            fill[i] = max(0, fill[i] - height[i])
        return sum(fill)
