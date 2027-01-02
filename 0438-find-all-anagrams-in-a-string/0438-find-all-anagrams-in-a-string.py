class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        n = len(p)
        k = sorted(p)
        for i in range(0, len(s)-n+1):
            if sorted(s[i:i+n]) == k:
                result.append(i)
        return result



