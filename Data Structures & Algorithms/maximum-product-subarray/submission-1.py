class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums: return 0
        minp = maxp = nums[0]
        globalmax = maxp
        for num in nums[1:]:
            candidates = (maxp * num, minp * num, num)
            maxp = max(candidates)
            minp = min(candidates)
            globalmax = max(maxp, globalmax)
        return globalmax