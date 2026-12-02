class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        trap_water = 0
        leftMax, rightMax = height[0], height[n - 1]
        l, r = 0, n - 1
        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                trap_water += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                trap_water += rightMax - height[r]
        return trap_water