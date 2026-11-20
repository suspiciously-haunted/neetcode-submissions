from functools import lru_cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @lru_cache(None)
        def change(amount, k):
            if amount==0:
                return 0
            if k<0 or amount<0:
                return float("inf")
            choice1 = change(amount, k-1)
            choice2 = 1+change(amount-coins[k], k)
            return min(choice1, choice2)
        res = change(amount, len(coins)-1)
        return res if res<float("inf") else -1