class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [[-1] * (amount + 1) for _ in range(len(coins))]
        coins.sort()
        def get(i, amount):
            if amount==0:
                return 0
            if i<0 or amount<0:
                return float("inf")
            if dp[i][amount]>=0:
                return dp[i][amount]
            dp[i][amount] = min(get(i-1, amount), 1+get(i, amount-coins[i]))
            return dp[i][amount]
        res = get(len(coins)-1, amount)
        return res if res!=float("inf") else -1