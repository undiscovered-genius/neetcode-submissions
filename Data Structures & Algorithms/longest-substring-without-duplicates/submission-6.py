class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp = {}
        l = 0
        mx = 0
        if len(s) == 1:
            return 1
        elif len(s) == 0:
            return 0
        elif len(s) == 2:
            if s[0] == s[-1]:
                return 1
            return 2    
        for i in range(len(s)):
            if s[i] in temp:
                # l = temp[s[i]]+1
                l = max(l, temp[s[i]] + 1)
            temp[s[i]] = i
            
            mx = max(mx, len(s[l:i+1]))
        return mx