class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        i  = 0 
        n = len(nums)
        sorted_nums = sorted(nums)
        result = set([])
        while (i < n):
            j = i + 1
            k = n - 1
            while j < k:
                if sorted_nums[j] + sorted_nums[k] == -sorted_nums[i]:
                    if (sorted_nums[i], sorted_nums[j], sorted_nums[k]) not in result:
                        result.add((sorted_nums[i], sorted_nums[j], sorted_nums[k]))
                    j+=1
                    k-=1
                elif sorted_nums[j] + sorted_nums[k] < -sorted_nums[i]:
                    j+=1
                else:
                    k-=1
            i+=1  
        return list(result)