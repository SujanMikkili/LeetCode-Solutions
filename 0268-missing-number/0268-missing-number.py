#O(n)
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(range(n + 1))
        actual = sum(nums)
        return total - actual

#O(n²)
"""class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n + 1):
            if i not in nums:
                return i"""