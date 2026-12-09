class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq=[]
        unique_ele=list(set(nums))
        for num in unique_ele:
            freq.append((num,nums.count(num)))
        freq.sort(key=lambda x:x[1],reverse=True)
        return [freq[i][0] for i in range(k)]