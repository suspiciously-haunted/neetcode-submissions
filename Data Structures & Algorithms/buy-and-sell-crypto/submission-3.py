class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        maxprice = 0
        minprice = float("inf")
        for p in prices:
            maxprofit = max(p - minprice, maxprofit)
            maxprice = max(maxprice, p)
            minprice = min(minprice, p)
        return max(0, maxprofit)