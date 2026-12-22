class Solution(object):
    def isValid(self, s):
        pairs = {')': '(', ']': '[', '}': '{'}   # closer -> its opener
        stack = []

        for char in s:
            if char not in pairs:          # opener
                stack.append(char)
            else:                          # closer
                if not stack:
                    return False
                top = stack.pop()
                if top != pairs[char]:
                    return False

        return not stack