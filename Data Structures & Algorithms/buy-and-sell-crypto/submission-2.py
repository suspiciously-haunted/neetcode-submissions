class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice = float("inf")
        for p in prices:
            minprice = min(minprice, p)
            maxprofit = max(maxprofit, p - minprice)
        return maxprofit