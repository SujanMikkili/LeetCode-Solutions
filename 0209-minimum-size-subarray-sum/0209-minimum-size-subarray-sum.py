"""class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        min_len=n+1
        for i in range(n):
            curr_sum=0
            for j in range(i,n):
                curr_sum+=nums[j]
                if curr_sum>=target:
                    min_len=min(min_len,j-i+1)
                    break
        return min_len if min_len != n+1 else 0"""
        

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        min_len=n+1
        start=0
        curr_sum=0
        for end in range(n):
            curr_sum+=nums[end]
            while curr_sum>=target:
                min_len=min(min_len,end-start+1)
                curr_sum -= nums[start]
                start+=1

        return min_len if min_len != n+1 else 0