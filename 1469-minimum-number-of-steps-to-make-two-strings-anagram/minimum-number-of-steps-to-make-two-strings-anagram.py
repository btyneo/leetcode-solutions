class Solution(object):
    def minSteps(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        s_contains = {}
        t_contains = {}
        difference = 0 
        for char in s:
            if char not in s_contains:
                s_contains[char] = 1 
            else:
                s_contains[char] += 1 
        
        for char in t:
            if char not in t_contains:
                t_contains[char] = 1 
            else:
                t_contains[char] += 1 
        for key, val in s_contains.items():
            if key not in t_contains:
                difference += val
            else:
                if (val - t_contains[key]) > 0:
                    difference += (val - t_contains[key])
        
        return difference