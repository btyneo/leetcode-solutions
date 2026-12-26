class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        dict1 = {}
        for char in s:
            if char not in dict1:
                dict1[char] = 1 
            else:
                dict1[char] += 1 

        for i, char in enumerate(s):
            if dict1[char] == 1:
                return i
        return -1 
        