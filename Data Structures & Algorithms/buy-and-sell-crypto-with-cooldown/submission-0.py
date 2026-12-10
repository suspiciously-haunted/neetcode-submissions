class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[-1]*2 for _ in range(n)]
        def buy(i, canBuy):
            if i>=n:
                return 0
            if dp[i][canBuy] != -1:
                return dp[i][canBuy]
            if canBuy:
                dp[i][canBuy] = max(buy(i+1, 0)-prices[i], buy(i+1, 1))
            else:
                dp[i][canBuy] = max(buy(i+1, 0), buy(i+2, 1)+prices[i])
            return dp[i][canBuy]
        return buy(0, 1)