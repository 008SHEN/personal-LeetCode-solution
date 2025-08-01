class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit = 0


        for i in range(len(prices)-1):
            if prices[i]<prices[i+1]:
                profit += prices[i+1]-prices[i]
        return profit 



class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        max_profit = 0
        i = 0
        n = len(prices)

        while i < n - 1:
            # Find next valley (buy point)
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1
            buy = prices[i]

            # Find next peak (sell point)
            while i < n - 1 and prices[i] <= prices[i + 1]:
                i += 1
            sell = prices[i]

            max_profit += sell - buy

        return max_profit
