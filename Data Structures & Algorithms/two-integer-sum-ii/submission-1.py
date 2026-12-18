class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Approac 1
        # temp = {}
        # for i in range(len(numbers)):
        #     if target-numbers[i] in temp:
        #         return [temp[target-numbers[i]]+1,i+1]
        #     else:
        #         temp[numbers[i]] = i
        
        # Approac 2
        i = 0
        j = len(numbers) - 1
        while (i < j):
            total = numbers[i] + numbers[j]
            if total == target:
                return [i+1, j+1]
            elif total < target:
                i += 1
            else:
                j -= 1
