class Solution:
    def numberOfSteps(self, num):
        steps = 0

        while num != 0:
            num = num // 2 if num % 2 == 0 else num - 1
            steps += 1

        return steps


n = int(input("Enter a number: "))

obj = Solution()
print("Number of steps:", obj.numberOfSteps(n))
