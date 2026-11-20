class Solution:
    def climbStairs(self, n: int) -> int:
        if n==1: return 1
        if n==2: return 2
        dp = [-1]*(n+1)
        dp[1] = 1
        dp[2] = 2
        def get(i):
            if dp[i]>=0:
                return dp[i]
            dp[i] = get(i-1)+get(i-2)
            return dp[i]
        return get(n)