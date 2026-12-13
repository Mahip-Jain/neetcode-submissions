class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        container with most water
        you are given an integer array heights

        heights[i] represents the height of the i'th bar

        you may choose any two bars to form a container,
        return the maxiumum amount of water a container can store

        calculate the area of water a container can store using:
        width * height
        where width is the distance between the two containers, so j - i
        and height is the smaller height of the two containers, so min(heights[i], heights[j])

        we need to find the max area

        brute force o(n^2)
        for each height check all other heights, and update maxarea variable

        too slow
        need to look for o(nlogn) or o(n) approach

        '''
        heights = sorted(enumerate(heights), key = lambda x: x[1])
        max_index = len(heights) - 1
        min_index = 0
        maxarea = 0
        checked_indices = set()
        for i in range(len(heights) - 1):
            checked_indices.add(heights[i][0])
            while min_index in checked_indices:
                min_index += 1
            while max_index in checked_indices:
                max_index -= 1
            maxarea = max(max(max_index - heights[i][0], heights[i][0] - min_index) * heights[i][1], maxarea)
        return maxarea


                