
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        def get(c, amt):
            if amt == 0:
                return 0
            if amt < 0:
                return float('inf')
            if c >= len(coins):
                return float('inf')
            if (c, amt) in dp:
                return dp[(c, amt)]
            use = 1 + get(c, amt - coins[c])
            skip = get(c + 1, amt)
            dp[(c, amt)] = min(use, skip)
            return dp[(c, amt)]
        ans = get(0, amount)
        return ans if ans != float('inf') else -1