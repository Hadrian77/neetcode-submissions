class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        stack = deque([])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        for x in range(len(grid)):
            for y in range(len(grid[x])):
                if grid[x][y] == 0:
                    stack.append((x,y,1))

        
        while stack:
            x,y,counter = stack.popleft()
            
            for i,j in directions:
                newx = x + i
                newy = y + j

                if newx >= 0 and newx < len(grid) and newy >= 0 and newy < len(grid[newx]):
                    if grid[newx][newy] > 0 and grid[newx][newy] > counter:
                        grid[newx][newy] = counter
                        stack.append((newx,newy,counter + 1))

            
            




