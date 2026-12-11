class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen={}
        for i in range(len(numbers)):
            comp=target-numbers[i]
            if comp in seen:
                return [seen[comp]+1,i+1]
            seen[numbers[i]]=i
        