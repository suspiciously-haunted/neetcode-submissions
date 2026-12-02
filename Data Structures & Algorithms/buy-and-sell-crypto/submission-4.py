class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice = float("inf")
        for p in prices:
            maxprofit = max(maxprofit, p - minprice)
            minprice = min(minprice, p)
        return maxprofit