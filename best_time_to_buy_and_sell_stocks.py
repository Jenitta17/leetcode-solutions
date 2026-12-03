class Solution(object):
    def maxProfit(self, prices):
        lowest = prices[0]
        best = 0
        for i in range(1, len(prices)):
            if prices[i] < lowest:
                lowest = prices[i]
            else:
                profit = prices[i] - lowest
                if profit > best:
                    best = profit
        return best
