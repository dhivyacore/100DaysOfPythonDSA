class Solution(object):
    def isPalindrome(self, y):
        if y < 0:
            return False
        original = y
        reverse = 0
        while y > 0:
            digit = y % 10
            reverse = (reverse * 10) + digit
            y = y // 10
        return reverse == original
s = Solution()
print(s.isPalindrome(141))
print(s.isPalindrome(-141))
print(s.isPalindrome(10))
