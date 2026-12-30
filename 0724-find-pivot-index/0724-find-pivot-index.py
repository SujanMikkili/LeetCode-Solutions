class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total=sum(nums)
        right,left_sum=0,0
        size=len(nums)
        while right<size:
            right_sum=total-left_sum-nums[right]
            if right_sum==left_sum:
                return right
            left_sum+=nums[right]
            right+=1
        return -1        