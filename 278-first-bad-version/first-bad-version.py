# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        mid = n / 2 
        start = 1
        end = n
        earliest_true = None 
        while start <= end:
            if isBadVersion(mid) == False:
                start = mid + 1 
            else:
                end = mid - 1 
                earliest_true = mid
            mid = (start + end) / 2 
        return earliest_true
            
                



            