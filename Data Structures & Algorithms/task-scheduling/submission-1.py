class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        stack = deque([])
        dic = {}
        heap = []

        for task in tasks:
            if task not in dic:
                dic[task] = 0
           
            dic[task] += 1

        
        for key,val in dic.items():
            heapq.heappush(heap,-val)

        counter = 0

        while heap or stack:
            if stack and stack[0][1] == counter:
                heapq.heappush(heap,(stack[0][0]))
                stack.popleft()
            
            if heap:
                cur = heapq.heappop(heap)
            else:
                counter += 1
                continue

            if  cur < -1:
                stack.append(((cur + 1) , n + counter+1))
        
            counter += 1
            

        return counter

