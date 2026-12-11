"""class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = list(set(nums))
        nums.sort()
        count=1
        long=1
        if not nums:
            return 0
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]+1:
                count+=1
            else:
                long=max(count,long)
                count=1
        return max(count,long)"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums_set = set(nums)
        longest = 1
        for num in nums_set:
            if num - 1 not in nums_set:
                curr = num
                curr_longest = 1
                while curr + 1 in nums_set:
                    curr += 1
                    curr_longest += 1
                longest = max(longest, curr_longest)
        return longest