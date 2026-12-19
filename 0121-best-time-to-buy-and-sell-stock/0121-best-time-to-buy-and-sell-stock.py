'''class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        profit=0
        for i in range(n):
            for j in range(i+1,n):
                temp=prices[j]-prices[i]
                if temp>profit:
                    profit=temp
        return profit'''



class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price=prices[0]
        max_price=0

        for current in prices:
            if current<min_price:
                min_price=current
            temp=current-min_price
            if temp>max_price:
                    max_price=temp
        return max_price