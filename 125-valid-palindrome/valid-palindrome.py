class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        new = "".join(m.lower() for m in s if m.isalnum())
        return new == new[::-1]