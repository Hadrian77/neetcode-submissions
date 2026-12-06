class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        top = 0
        copy = []
        for i in range(len(arr) -1,-1,-1):
            temp = top
            top = max(top,arr[i])
            arr[i] = temp

        arr[len(arr)-1] = -1
        return arr