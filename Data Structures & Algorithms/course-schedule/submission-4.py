class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj = {i: [] for i in range(numCourses)}
        visited = set()

        for pre in prerequisites:
            adj[pre[0]].append(pre[1])


        
        def dfs(course):
            
            
            if course in visited:
                return False

            if not adj[course]:
                return True
            
            visited.add(course)
            for crs in adj[course]:
                if not dfs(crs):
                    return False
            
            adj[course] = []
            visited.remove(course)
            return True


        for i in range(numCourses):
            if not dfs(i):
                return False

        return True   

            

            
                


        
