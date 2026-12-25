class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxProfit = 0
        cheapest = prices[0]
        best = 0
        for i in range(len(prices)):
            best = max(best,prices[i]-cheapest)
            cheapest = min(cheapest,prices[i])
        return best