class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        i = 0
        while i < len(nums) - 1:
            
            if (len(nums) - 1) - i - nums[i] <= 0:
                return True

            if nums[i] == 0:
                return False

            curmaxindex = i + 1
            for j in range(i + 1, nums[i] + i + 1):
                if nums[curmaxindex] <= nums[j] + (j - curmaxindex):
                    curmaxindex = j
            
            i = curmaxindex

        return True


        [1,2,0,1,0]
