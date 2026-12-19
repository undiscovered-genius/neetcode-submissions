class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Approach 1
        # mx = 0
        # ln = len(prices)
        # for i in range(ln-1):
        #     for r in range(i+1,ln):
        #         mx = max(mx, prices[r]-prices[i])
        # return mx

        # Approach 2
        mx = 0
        if len(prices) == 0:
            return 0
        mn = prices[0]
        for i in prices:
            mx = max(mx,i-mn)
            mn = min(mn,i)
        return mx