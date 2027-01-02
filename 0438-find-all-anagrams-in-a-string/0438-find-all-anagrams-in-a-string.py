"""class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        n = len(p)
        k = sorted(p)
        for i in range(0, len(s)-n+1):
            if sorted(s[i:i+n]) == k:
                result.append(i)
        return result"""


from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        n = len(p)
        k = Counter(p)
        temp = Counter()

        for i in range(len(s)):
            temp[s[i]] += 1

            if i >= n:
                temp[s[i-n]] -= 1

                if temp[s[i-n]] == 0:
                    del temp[s[i-n]]

            if temp == k:
                result.append(i-n+1)

        return result



