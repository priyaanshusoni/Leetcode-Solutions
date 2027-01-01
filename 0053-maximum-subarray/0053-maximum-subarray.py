class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        current_sum = nums[0]

        max_sum = current_sum

        n = len(nums)

        for i in range(1,n):

            current_sum = max((nums[i] + current_sum) , nums[i])

            max_sum = max(current_sum , max_sum)

        return max_sum
        