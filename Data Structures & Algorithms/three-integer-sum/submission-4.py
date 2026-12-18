class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        arr = []
        l = len(nums)
        # print(nums)
        # if l == 3:
        #     return [nums]

        for i in range(l-2):

            lf = i+1
            r = l-1
            # print(i, lf, r)
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            while lf < r:
                
                if nums[i] + nums[lf] + nums[r] == 0:
                    arr.append([nums[i],nums[lf],nums[r]])
                    lf += 1
                    r -= 1
                    # break
                    while lf < r and nums[lf] == nums[lf-1]:
                        lf += 1
                    while lf<r and nums[r] == nums[r+1]:
                        r -= 1
                elif nums[i]+nums[lf]+nums[r] > 0:
                    r -= 1
                else:
                    lf += 1
        # print(arr)
        return arr