class Solution:
    def jump(self, nums: List[int]) -> int:
        
        i = 0
        counter = 0
        while i < len(nums) - 1:
            
            if nums[i] >= len(nums) - 1 - i:
                counter += 1
                break

            maxindex = i + 1

            for j in range(i + 1, i + nums[i] + 1):
                if nums[j] + j >= nums[maxindex] + maxindex:
                    maxindex = j

            i = maxindex
            counter += 1

        return counter


        [2,4,1,1,1,1]