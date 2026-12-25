class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1 + num2

obj = Solution()

print(obj.sum(8, 3))
print(obj.sum(-8, 3))
print(obj.sum(0, 0))
print(obj.sum(-100, 100))
