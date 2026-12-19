"""class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k % n
        for i in range(k):
            last = nums[n - 1]
            for j in range(n - 1, 0, -1):
                nums[j] = nums[j - 1]
            nums[0] = last"""



class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        nums[:] = nums[-k:] + nums[:-k]