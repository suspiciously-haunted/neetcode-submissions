class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currsum = -10000
        bestsum = -10000
        for x in nums:
            currsum = max(x, currsum+x)
            bestsum = max(currsum, bestsum)
        return bestsum