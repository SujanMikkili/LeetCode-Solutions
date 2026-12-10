"""class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        answer=[]
        for i in range (n):
            product = 1
            for j in range(n):
                if i != j:
                    product*=nums[j]
            answer.append(product)
        return answer"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n

        left = 1
        for i in range(n):
            result[i] = left
            left = left * nums[i]

        right = 1
        for i in range(n - 1, -1, -1):
            result[i] = result[i] * right
            right = right * nums[i]

        return result

