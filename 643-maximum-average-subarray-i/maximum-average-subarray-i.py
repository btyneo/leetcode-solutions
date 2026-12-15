class Solution(object):
   #note: in python if both are integers, division will automatically be floor division

    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        window_sum = sum(nums[:k])
        best = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]   # add the new element, drop the oldest
            best = max(best, window_sum)

    
        return best/float(k)
