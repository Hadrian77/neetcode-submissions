class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        n = len(nums)
        xorr = n
        for i in range(n):
            xorr = xorr ^ nums[i] ^ i 


        return xorr