class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_area = 0
        stack = []
        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                idx = stack.pop()
                width = i - stack[-1] -1 if stack else i
                max_area = max(max_area, width*heights[idx])
            stack.append(i)
        while stack:
            idx = stack.pop()
            width = n - stack[-1] -1 if stack else n
            max_area = max(max_area, width*heights[idx])
        return max_area
        