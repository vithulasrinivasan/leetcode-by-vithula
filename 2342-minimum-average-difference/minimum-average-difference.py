class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        if n==1:
            return 0

        left, right = 0, sum(nums)
        min_index = 0
        global_avg_diff = float('inf')

        for i in range(n):
            left += nums[i]
            right -= nums[i]
            
            local_avg_diff = abs(left//(i+1) - (right//(n-i-1) if i<n-1 else 0))

            if local_avg_diff < global_avg_diff :
                global_avg_diff = local_avg_diff
                min_index = i

        return min_index
            

