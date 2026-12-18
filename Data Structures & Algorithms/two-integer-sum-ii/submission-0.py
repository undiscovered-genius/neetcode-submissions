class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        temp = {}
        for i in range(len(numbers)):
            if target-numbers[i] in temp:
                return [temp[target-numbers[i]]+1,i+1]
            else:
                temp[numbers[i]] = i
                