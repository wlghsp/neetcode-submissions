class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_p = 0
        for price in prices:
            min_price = min(min_price, price)
            max_p = max(max_p, price - min_price)
        return max_p