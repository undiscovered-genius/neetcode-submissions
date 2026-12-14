class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l = len(nums)
        if l == 0:
            return 0
        temp = nums[0]
        tempi = 0
        
        if temp == val:
            count = 1
        else:
            count = 0
        for i in range(1,l):
            if nums[i] == val:
                count += 1
                # if nums[i-1] != val:
                #     temp = nums[i]
                #     tempi = i
                if nums[tempi] != val:
                    temp = nums[tempi+1]
                    tempi = tempi+1
            else:
                if nums[tempi] == val:
                    nums[tempi] = nums[i]
                    nums[i] = temp
                temp = nums[tempi+1]
                tempi += 1 
        print(l-count, nums)
        return l-count

