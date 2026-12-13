class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_dict = {}
        for i in strs:
            temp = "".join(sorted(i))
            if temp in strs_dict:
                strs_dict[temp].append(i)
            else:
                strs_dict[temp] = [i]
        return list(strs_dict.values())