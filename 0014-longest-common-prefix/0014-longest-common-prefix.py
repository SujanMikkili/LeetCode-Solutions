class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = ""
        for i in range(len(strs[0])):
            character = strs[0][i]
            for word in strs:
                if i >= len(word) or word[i] != character:
                    return prefix
            prefix = prefix + character
        return prefix