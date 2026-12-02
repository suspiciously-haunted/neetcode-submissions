class Solution:
    def trap(self, height: List[int]) -> int:
        maxl, maxr = 0, 0
        l, r = 0, len(height)-1
        total = 0
        while l < r:
            maxl = max(maxl, height[l])
            maxr = max(maxr, height[r])
            if height[l]<height[r]:
                total+=(maxl-height[l])
                l+=1
            else:
                total+=(maxr-height[r])
                r-=1
        return total
