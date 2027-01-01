class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        j = 0
        maxLength = 0
        charSet = set()
        
        for i in range(len(s)):
            while s[i] in charSet:
                charSet.remove(s[j])
                j += 1
            charSet.add(s[i])
            maxLength = max(maxLength, i-j+1)
        return maxLength