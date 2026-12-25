class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return 2 * n
obj = Solution()
print(obj.smallestEvenMultiple(1))
print(obj.smallestEvenMultiple(5))
print(obj.smallestEvenMultiple(8))
