class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = {}
        count = 0
        nums = set(nums)
        for i in nums:
            if i-1 in nums:
                continue
            elif i in nums:
                if i in d:
                    continue
                l = 1
                d[i] = 1
                i = i + 1
                while i in nums:
                    d[i] = 1
                    i = i+1
                    l += 1
                count = max(count, l)
        return count
        