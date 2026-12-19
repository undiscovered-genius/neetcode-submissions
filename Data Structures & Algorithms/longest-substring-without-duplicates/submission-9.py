class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Approach 1
        # temp = {}
        # l = 0
        # mx = 0
        # if len(s) == 1:
        #     return 1
        # elif len(s) == 0:
        #     return 0
        # elif len(s) == 2:
        #     if s[0] == s[-1]:
        #         return 1
        #     return 2    
        # for i in range(len(s)):
        #     if s[i] in temp:
        #         # l = temp[s[i]]+1
        #         l = max(l, temp[s[i]] + 1)
        #     temp[s[i]] = i
            
        #     mx = max(mx, len(s[l:i+1]))
        # return mx

        # Approach 2
        l = 0
        r = 0
        seen = set()
        max_size = 0

        for r in range(len(s)):

            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])

            diff = (r - l )+ 1
            max_size = max(diff, max_size)
            

        
        return max_size