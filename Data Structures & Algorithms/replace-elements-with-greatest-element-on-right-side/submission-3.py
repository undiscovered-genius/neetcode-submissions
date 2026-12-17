class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxx = -1
        
        l = len(arr)
        if l == 1:
            return [-1]
        elif l == 2:
            return [max(arr[0],arr[-1]),-1]
        mx = arr[-1]
        for i in range(l-2,-1,-1):
            maxx = max(maxx,mx)
            # print(i, arr[i], maxx)
            mx = arr[i]
            arr[i] = maxx

        arr[-1] = -1
        return arr