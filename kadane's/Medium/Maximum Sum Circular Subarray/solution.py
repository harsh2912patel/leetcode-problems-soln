class Solution:
    def maxSubarraySumCircular(self, nums):
        total = nums[0]

        max_current = min_current = nums[0]
        max_sum = min_sum = nums[0]

        for num in range(1,len(nums)):
            max_current = max(nums[num], max_current + nums[num])
            max_sum = max(max_sum, max_current)

            min_current = min(nums[num], min_current + nums[num])
            min_sum = min(min_sum, min_current)
            
            total += nums[num]

        if max_sum < 0:
            return max_sum

        return max(max_sum, total - min_sum)
