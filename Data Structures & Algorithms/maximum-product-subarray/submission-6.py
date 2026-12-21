class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        globalmin, globalmax = nums[0], nums[0]
        result = nums[0]
        for n in nums[1:]:
            tempmax = max(n*globalmin, n*globalmax, n)
            tempmin = min(n*globalmin, n*globalmax, n)
            globalmax, globalmin = tempmax, tempmin
            result = max(globalmax, result)
        return result