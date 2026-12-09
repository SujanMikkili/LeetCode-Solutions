#array

"""class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq=[]
        unique_ele=list(set(nums))
        for num in unique_ele:
            freq.append((num,nums.count(num)))
        freq.sort(key=lambda x:x[1],reverse=True)
        return [freq[i][0] for i in range(k)]"""

#sorting

"""class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        sorted_ele =sorted(freq.items(),key=lambda x:x[1],reverse=True)
        return [sorted_ele[i][0] for i in range(k)]"""


#Hashing
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = Counter(nums)
        result = []

        for num, count in freq.most_common(k):
            result.append(num)

        return result