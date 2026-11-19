class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height)-1
        leftmax, rightmax = 0, 0
        areas = 0
        while l < r:
            if height[l]<=height[r]:
                if height[l]>=leftmax:
                    leftmax = height[l]
                else:
                    areas+=(leftmax-height[l])
                l+=1
            else:
                if height[r]>=rightmax:
                    rightmax = height[r]
                else:
                    areas+=(rightmax-height[r])
                r-=1
        return areas