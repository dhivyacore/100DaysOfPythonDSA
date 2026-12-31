class Solution(object):
    def numberOfMatches(self, n):
        total = 0
        while n > 1:
            if n % 2 == 0:
                matches = n // 2
                n = n // 2
            else:
                matches = (n - 1) // 2
                n = (n - 1) // 2 + 1
            total = total + matches
        return total
solution = Solution()
print(solution.numberOfMatches(14)) 
