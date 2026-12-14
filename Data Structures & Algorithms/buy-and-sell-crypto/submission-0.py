class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        # l sell, r buy (r =1 - comes after always)
        tp = 0

        while r < len(prices):
            if prices[l] < prices [r]:
                prof = prices[r] - prices[l]
                tp = max(tp, prof)
            else:
                l = r
            r += 1
        return tp

