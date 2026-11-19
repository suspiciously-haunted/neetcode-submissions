class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        half = total//2
        if total%2!=0: return False
        dp = [False] * (half+1)
        dp[0] = True
        for num in nums:
            for i in range(half, num-1, -1):
                dp[i] = dp[i] or dp[i-num]
        return dp[half]