class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        maxarea = heights[0]
        stack = [[heights[0], 0]]
        for i in range(1, len(heights)):
            y = i
            while stack and heights[i] < stack[-1][0]:
                y = stack[-1][1]
                area = stack[-1][0] * (i - stack[-1][1])
                if area > maxarea:
                    maxarea = area
                stack.pop()
            stack.append([heights[i], y])
                
        while stack:
            area = stack[-1][0] * (len(heights) - stack[-1][1])
            if area > maxarea:
                maxarea = area
            stack.pop()
        return maxarea

