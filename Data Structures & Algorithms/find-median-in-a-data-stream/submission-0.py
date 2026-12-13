class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []
        self.counter = 0
        

    def addNum(self, num: int) -> None:
        

        if self.right and num > self.right[0]:
            heapq.heappush(self.right,num)
        else:
            heapq.heappush(self.left,-num)
        
        if len(self.left) - len(self.right) > 1:
            heapq.heappush(self.right,(-heapq.heappop(self.left)))
        
        if len(self.right) - len(self.left) > 0:
            heapq.heappush(self.left,-(heapq.heappop(self.right)))
        
        

        self.counter += 1

      

    def findMedian(self) -> float:

        if self.counter % 2 == 0:
            return (-(self.left[0]) + self.right[0])/2
        else:
            return -(self.left[0])
        
        