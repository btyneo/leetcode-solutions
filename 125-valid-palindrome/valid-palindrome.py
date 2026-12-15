class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stripped = "".join(m.lower() for m in s if m.isalnum())
        if len(stripped) <= 1:
            return True 
        end = len(stripped) - 1
        for i in range(len(stripped)):
            if i >= end:
                return True 
            if stripped[i] == stripped[end]:
                end -= 1
            else:
                return False 
        return False 