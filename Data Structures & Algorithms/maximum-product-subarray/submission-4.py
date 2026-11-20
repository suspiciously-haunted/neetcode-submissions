class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        globalmin, globalmax = nums[0], nums[0]
        minprod, maxprod = nums[0], nums[0]
        for x in nums[1:]:
            minprod, maxprod = min(x, x*maxprod, x*minprod), max(x, x*maxprod, x*minprod)
            globalmax = max(maxprod, globalmax)
        return globalmax