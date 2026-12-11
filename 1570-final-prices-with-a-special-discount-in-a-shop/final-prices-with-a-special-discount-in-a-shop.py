class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        for l in range(len(prices)):
            for r in range(l+1,len(prices)):
                if prices[r]<=prices[l]:
                    prices[l]=(prices[l]-prices[r])
                    break
        
        return prices
        
