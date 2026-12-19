class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(range(n + 1))
        actual = sum(nums)
        return total - actual