class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        
        if len(nums) < 2:
            return True

        is_increasing = nums[0] < nums[len(nums)-1]

        if is_increasing:
            last = float('-inf')
            for num in nums:
                if num < last:
                    return False
                last = num
            
            return True

        else:
            last = float('inf')
            for num in nums:
                if num > last:
                    return False
                last = num
            return True
