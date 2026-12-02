class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [False]*n
        dp[-1]=True
        for i in range(n-2, -1, -1):
            for k in range(nums[i]+1):
                if i+k>=n-1 or dp[i+k]:
                    dp[i]=True
                    break
        return dp[0]