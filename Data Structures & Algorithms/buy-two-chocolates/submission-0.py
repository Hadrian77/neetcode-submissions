class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        
        sortedprice = sorted(prices)
        cur = money

        for i in range(2):
            cur -= sortedprice[0]
            sortedprice.pop(0)


            



        return cur if cur >= 0 else money