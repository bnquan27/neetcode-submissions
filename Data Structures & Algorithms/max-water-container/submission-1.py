class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i, j = 0,  n - 1
        max = -1
        while (i < j):
            width = j - i
            height = min(heights[i], heights[j])
            volume = width * height
            if volume > max:
                max = volume 
            if heights[i] <= heights[j]:
                i+=1
            else:
                j-=1
        return max