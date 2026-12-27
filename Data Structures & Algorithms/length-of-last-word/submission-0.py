class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        counter = 0
        result = 0
        for c in s:
            if c.isspace():
                
                counter = 0
            else:
                
                counter += 1
                result = counter
        
        return counter if counter > 0 else result