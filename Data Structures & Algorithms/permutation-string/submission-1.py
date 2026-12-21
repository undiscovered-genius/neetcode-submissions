class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        t1 = {}
        for i in s1:
            if i in t1:
                t1[i] += 1
            else:
                t1[i] = 1
        
        t2 = {}
        for i in range(len(s1)):
            char = s2[i]
            if char in t2:
                t2[char] += 1
            else:
                t2[char] = 1
                
        if t2 == t1:
            return True
        
        for i in range(len(s1), len(s2)):
            c = s2[i]
            if c in t2:
                t2[c] += 1
            else:
                t2[c] = 1
            t2[s2[i-len(s1)]] -= 1
            if t2[s2[i-len(s1)]] == 0:
                t2.pop(s2[i-len(s1)], None)
        
            if t2 == t1:
                return True
        return False
        