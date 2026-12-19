class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mx = 0
        ln = len(prices)
        for i in range(ln-1):
            for r in range(i+1,ln):
                mx = max(mx, prices[r]-prices[i])
        return mx