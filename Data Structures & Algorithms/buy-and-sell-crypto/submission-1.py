class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minbuy = float("inf")
        for p in prices:
            minbuy = min(minbuy, p)
            maxprofit = max(maxprofit, p-minbuy)
        return maxprofit