class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        trap_water = 0
        l = 0
        max_num = height[l]
        prefix_max = [0] * n
        suffix_max = [0] * n
        while l < n:
            prefix_max[l] = max(max_num, height[l])
            max_num = prefix_max[l]
            l += 1
        r = n - 1
        max_num = height[r]
        while r >= 0:
            suffix_max[r] = max(max_num, height[r])
            max_num = suffix_max[r]
            r -= 1
        for i in range(n):
            trap_water += min(prefix_max[i], suffix_max[i]) - height[i]
        return trap_water
