class Solution:
    def maxArea(self, heights: List[int]) -> int:
        currmax = 0
        l, r = 0, len(heights)-1
        while r>l:
            area = (r-l)*min(heights[l],heights[r])
            currmax = max(currmax, area)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return currmax