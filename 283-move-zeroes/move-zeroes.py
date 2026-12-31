class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        count = 0
        for i, num in enumerate(nums):
            if num == 0:
                count += 1
            else:
                nums[i - count] = num
        for i in range(count):
            nums[-1 - i] = 0
