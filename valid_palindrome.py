class Solution(object):
    def isPalindrome(self, s):
        cleaned = []
        for c in s:
            if c.isalnum():
                cleaned.append(c.lower())
        left = 0
        right = len(cleaned) - 1
        while left < right:
            if cleaned[left] != cleaned[right]:
                return False
            left = left + 1
            right = right - 1
        return True
