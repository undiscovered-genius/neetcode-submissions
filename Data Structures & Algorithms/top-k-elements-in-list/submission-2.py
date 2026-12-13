class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicts = {}
        temp = []
        for i in nums:
            dicts[i] = dicts.get(i,0)+1
   
        for x,y in dicts.items():
            temp.append([y,x])
        # print(temp)
        temp.sort(reverse=True)
        # print('temp: ',temp)
        temp2 = []
        for i in range(k):
            temp2.append(temp[i][-1])
        return temp2