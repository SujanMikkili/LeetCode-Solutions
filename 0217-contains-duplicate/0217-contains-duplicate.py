class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        checking=set()
        for num in nums:
            if num in checking:
                return True
            checking.add(num)
        return False
        