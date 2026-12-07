class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = []
        n = len(prices)
        for i in range(n):
            for j in range(i + 1, n):
                if prices[j] <= prices[i]:
                    ans.append(prices[i] - prices[j])
                    break
            else:
                ans.append(prices[i])
        return ans
