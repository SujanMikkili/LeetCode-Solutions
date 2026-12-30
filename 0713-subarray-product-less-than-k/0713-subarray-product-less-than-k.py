class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        count=0
        product=1
        if k<=1:
            return count
        left=right=0
        size=len(nums)
        while right<size:
            product*=nums[right]
            while product>=k:
                product//=nums[left]
                left+=1
            count+=(right-left+1)
            right+=1
        return count
        