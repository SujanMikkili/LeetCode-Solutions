"""class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        non_zeros = [num for num in nums if num != 0]
        zeros = len(nums) - len(non_zeros)
        nums[:] = non_zeros + [0] * zeros"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        k = 0
        n=len(nums)
        for i in range(n):
            if nums[i] != 0:
                nums[k], nums[i] = nums[i], nums[k]
                k += 1