class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = [0 for _ in range(len(nums)+1)]
        dp[len(nums)] = 1
        top = 0
        for i in range(len(nums) -1,-1,-1):
            for j in range(i, len(nums)):
                if nums[i] < nums[j]:
                    dp[i] = max(1 + dp[j],dp[i])
                    top = max(top,dp[i])
            if dp[i] < 1:
                dp[i] = 1
        
        return max(dp[0],top)

     
        

        