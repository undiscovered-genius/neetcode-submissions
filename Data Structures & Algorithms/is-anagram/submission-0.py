class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l1 = len(s)
        l2 = len(t)
        if l1 != l2:
            return False
        else:
            temp = {}
            for i in range(0,l1):
                if s[i] not in temp:
                    temp[s[i]] = 1
                else:
                    temp[s[i]] += 1
                if t[i] not in temp:
                    temp[t[i]] = -1
                else:
                    temp[t[i]] -= 1
            final = list(set(temp.values()))
            if len(final) == 1 and final[0] == 0:
                return True
            return False

        