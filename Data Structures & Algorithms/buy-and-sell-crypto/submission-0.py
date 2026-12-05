class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        for i in range(0,len(prices)):
         l,r=i,len(prices)-1
        
         while l<r:
            if prices[l]>prices[r]:
                r-=1
            else:
                maxprofit=max(maxprofit,(prices[r]-prices[l]))
                r-=1
        return maxprofit

    maxProfit("", [10,1,5,6,7,1])