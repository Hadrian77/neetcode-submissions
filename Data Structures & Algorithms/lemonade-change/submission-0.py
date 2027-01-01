class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        
        can = {
            5:0,
            10:0,
            20:0
        }
        

        for bill in bills:
            can[bill] += 1
            total = bill - 5
            
            while total:
                if can[20] and total - 20 >= 0:
                    total -= 20
                    can[20] -= 1
                    continue
                
                elif can[10] and total - 10 >= 0:
                    total -= 10
                    can[10] -= 1
                    continue

                elif can[5] and total - 5 >= 0:
                    total -= 5
                    can[5] -= 1
                    continue
                
                else:
                    return False

        return True      
                    
