class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = {}
        count = 0
        nums = set(nums)
        for i in nums:
            if i-1 not in nums:
                l = 1
                while i+l in nums:
                    l += 1
                count = max(count, l)
        return count
        