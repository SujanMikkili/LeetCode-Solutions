"""class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        maximum=0
        for i in range(n):
            for j in range(i+1,n):
                area=min(height[i],height[j])*(j-i)
                maximum=max(maximum,area)
        return maximum"""



class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        maximum = 0
        while left < right:
            area = min(height[left], height[right]) * (right - left)
            maximum = max(maximum, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return maximum


