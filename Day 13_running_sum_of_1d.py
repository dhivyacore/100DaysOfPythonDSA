class Solution:
    def runningSum(self, nums):
        result = []
        total = 0
        for num in nums:
            total += num
            result.append(total)
        return result
obj = Solution()
nums = [1, 2, 3, 4] 
print(obj.runningSum(nums))