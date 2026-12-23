"""class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        maximum = 0
        for i in range(len(nums) - k + 1):
            sub = nums[i:i+k]
            if len(set(sub)) == k:
                maximum = max(maximum, sum(sub))
        return maximum"""


class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        seen = set()
        left = 0
        total = 0
        maximum = 0
        for right in range(len(nums)):
            while nums[right] in seen or len(seen) == k:
                seen.remove(nums[left])
                total -= nums[left]
                left += 1
            seen.add(nums[right])
            total += nums[right]

            if len(seen) == k:
                maximum = max(maximum, total)

        return maximum
