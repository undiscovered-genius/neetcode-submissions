class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        l = len(nums)
        if l == 1:
            if nums[0] == 1:
                return 1
            else:
                return count
        temp_count = 0
        if nums[0] == 1:
            count = 1
            temp_count = 1
        for i in range(1,l):
            if nums[i] == 1:
                temp_count += 1
            if nums[i] == 0:
                temp_count = 0
            count = max(count,temp_count)
        return count