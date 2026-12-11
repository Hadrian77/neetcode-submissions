class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        target = sum(nums)//2

        if sum(nums) %2 != 0:
            return False
        


        dp = [False for _ in range(target + 1)]
        dp[0] = True

        for num in nums:
            for i in range(len(dp) -1, num - 1, -1):
                
                dp[i] = dp[i] or dp[i - num]

        
        return dp[target]
        
       
      