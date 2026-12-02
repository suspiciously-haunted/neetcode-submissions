class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        globalmin, globalmax = nums[0], nums[0]
        maxprod = nums[0]
        for n in nums[1:]:
            prevmin, prevmax = globalmin, globalmax
            globalmin = min(n, prevmin * n, prevmax * n)
            globalmax = max(n, prevmin * n, prevmax * n)
            maxprod = max(maxprod, globalmax)
        return maxprod