class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        m = sum(nums)
        dp = [[-1]*(2*m+1) for _ in range(n)]
        def aux(i, currsum):
            if i>=n:
                if currsum==target: return 1
                else: return 0
            if dp[i][currsum+m]>=0: return dp[i][currsum+m]
            dp[i][currsum+m] = aux(i+1, currsum-nums[i])+aux(i+1, currsum+nums[i])
            return dp[i][currsum + m]
        return aux(0, 0)