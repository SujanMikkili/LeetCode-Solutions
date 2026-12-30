"""class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        s = []
        for i in range(len(nums) - k + 1):
            s.append(max(nums[i:i+k]))
        return s"""

"""class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        s = []
        left = right = 0
        size = len(nums)
        while right < size:
            if right - left + 1 == k:
                s.append(max(nums[left:right+1]))
                left += 1
            right += 1
        return s"""


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        s = []
        q = []
        head = 0
        left = right = 0
        size = len(nums)
        while right < size:
            while head < len(q) and nums[q[-1]] < nums[right]:
                q.pop()
            q.append(right)
            if right - left + 1 == k:
                s.append(nums[q[head]])
                if q[head] == left:
                    head += 1
                left += 1
            right += 1
        return s