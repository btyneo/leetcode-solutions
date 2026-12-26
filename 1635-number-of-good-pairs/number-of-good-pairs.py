class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0 
        for pos1, i in enumerate(nums):
            for pos2, j in enumerate(nums):
                if pos1 < pos2 and j == i:
                    count += 1 
        return count 

