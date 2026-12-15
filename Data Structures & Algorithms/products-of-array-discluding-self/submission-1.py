class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        temp = [1] * l
        j = 1
        for i in range(l):
            temp[i] = temp[i]*j
            j = j*nums[i]
        # print(temp)
        j = 1
        for i in range(l-1,-1,-1):
            temp[i] = temp[i]*j
            j = j*nums[i]
        return temp
        