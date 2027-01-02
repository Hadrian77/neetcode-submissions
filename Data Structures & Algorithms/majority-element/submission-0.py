class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        count = defaultdict(int)

        for x in nums:
            count[x] += 1

        highest = 0
        result = None
        
        for key,val in count.items():
            if highest < val:
                highest = val
                result = key

        return result 