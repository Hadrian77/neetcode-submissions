class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        result = []
                

        def pac(x,y):
            cur = heights[x][y]
            visited = set()
            stack = deque([(x,y,cur)])

            while stack:
                for _ in range(len(stack)):
                    x,y,cur = stack.popleft()
                    for i,j in directions:
                        curx = x + i
                        cury = y + j
                        if curx < 0 or cury < 0:
                            return True
                        else:
                            if (curx,cury) not in visited and curx < len(heights) and cury < len(heights[x]) and cur >= heights[curx][cury] :
                                visited.add((curx,cury))
                                stack.append((curx,cury,heights[curx][cury]))
                
            
                
        
        def atl(x,y):
            cur = heights[x][y]
            visited = set()
            stack = deque([(x,y,cur)])

            while stack:
                for _ in range(len(stack)):
                    x,y,cur = stack.popleft()
                    for i,j in directions:
                        curx = x + i
                        cury = y + j
                        if curx >= len(heights) or cury >= len(heights[x]):
                            return True
                        else:
                            if (curx,cury) not in visited and cur >= heights[curx][cury] and curx >= 0 and cury >= 0:
                                visited.add((curx,cury))
                                stack.append((curx,cury,heights[curx][cury]))
                

        
        for x in range(len(heights)):
            for y in range(len(heights[x])):
                if pac(x,y) and atl(x,y):
                    result.append([x,y])


        return result