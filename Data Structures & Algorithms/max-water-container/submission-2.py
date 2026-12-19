class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mx = 0
        i = 0
        r = len(heights)-1

        while i<r:
            h = min(heights[i], heights[r])
            w = r - i
            mx = max(mx, h*w)

            if heights[i] < heights[r]:
                i += 1
            else:
                r -= 1
        return mx