class Solution(object):
    def isPalindrome(self, n):
        num = n
        result = 0

        while num>0:
            ld = num % 10           # large_digit
            result = (result * 10) + ld
            num = num // 10

        return result == n    