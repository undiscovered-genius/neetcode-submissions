class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Approach 1
        # l1 = len(s)
        # l2 = len(t)
        # if l1 != l2:
        #     return False
        # else:
        #     temp = {}
        #     for i in range(0,l1):
        #         if s[i] not in temp:
        #             temp[s[i]] = 1
        #         else:
        #             temp[s[i]] += 1
        #         if t[i] not in temp:
        #             temp[t[i]] = -1
        #         else:
        #             temp[t[i]] -= 1
        #     final = list(set(temp.values()))
        #     if len(final) == 1 and final[0] == 0:
        #         return True
        #     return False
        
        # Approach 2
        dict_s = {}
        dict_t = {}
        for i in s:
            dict_s[i] = dict_s.get(i,0)+1
        for i in t:
            dict_t[i] = dict_t.get(i,0)+1
        if dict_s == dict_t:
            return True
        return False

        