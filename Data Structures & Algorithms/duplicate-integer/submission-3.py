class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupe = set()

        for x in nums:
            if x in dupe:
                return True
            else:
                dupe.add(x)

        return False