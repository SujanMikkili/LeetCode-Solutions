"""class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        max_length=0
        for i in range(n):
            seen=[]
            for j in range(i,n):
                if s[j] in seen:
                    break
                seen.append(s[j])
                length=j-i+1
                max_length=max(max_length,length)
        return max_length"""



class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique_chars=set()
        start=0
        max_length=0
        for end in range(len(s)):
            while s[end] in unique_chars:
                unique_chars.remove(s[start])
                start+=1
            unique_chars.add(s[end])
            length=end-start+1
            max_length=max(max_length,length)
        return max_length
     