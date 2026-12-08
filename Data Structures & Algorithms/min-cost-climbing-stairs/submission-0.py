class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1]*(n+1)
        dp[n-1] = cost[n-1]
        dp[n-2] = cost[n-2]
        def get(i):
            if dp[i]>=0: return dp[i]
            dp[i] = cost[i] + min(get(i + 1), get(i + 2))
            return dp[i]
        return min(get(0), get(1) if n>=1 else float("inf"))
