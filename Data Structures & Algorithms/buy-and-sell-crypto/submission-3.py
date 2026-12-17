class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max_profit = 0
        # for i in range(len(prices)):
        #     for j in range(i + 1, len(prices)):
        #         max_profit = max(max_profit, prices[j] - prices[i])
        # return max_profit


        '''
        this is o(n^2)

        i now need to look for o(n) solution


        we obviously want to buy at the lowest price and sell at the highest price
        (kind of though, not exact)
        this is because buying at min(heights) and selling at max(heights) isnt always posisble
        this is because you can only sell after buying, so max(heights must be after min(heights)
        which is not necessarily the case


        so if we buy at index n, the max profit is selling at the max of the remaining indexes to the right
        how can we keep track of the maximum of the remaining items though
        theoretically, o(n) approach would work if we somehow know the max_index from the right at every index
        well cant we just calculate this in one pass? from right to left?

        ok so we first do one pass and store the maxprice (over the remaining indices to the right of the current index) in a maxprice array
        then o(n) loop through prices, if we buy at prices[i] then profit is maxprices[i] - prices[i]
        then maxprofit = max(maxprofit, maxprices[i] - prices[i])

        we can ignore the last index in maxprices[] since we cant sell if we buy at the right price, and also there are no remaining indices to calculate the max to the right from

        '''

        maxprices = [0 for i in range(len(prices))]
        for i in reversed(range(len(prices) - 1)):
            maxprices[i] = max(maxprices[i + 1], prices[i + 1])
        maxprofit = 0
        for i in range(len(prices) - 1):
            maxprofit = max(maxprofit, maxprices[i] - prices[i])
        return maxprofit
