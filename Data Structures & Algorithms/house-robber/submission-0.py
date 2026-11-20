class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1]*n
        def get(i):
            if i>=n:
                return 0
            if dp[i]>=0:
                return dp[i]
            dp[i] = max(nums[i]+get(i+2), get(i+1))
            return dp[i]
        return get(0)