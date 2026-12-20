class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prevMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            prevMap[crs].append(pre)
        
        done = set()
        visited = set()
        res = []

        def dfs(crs):
            if crs in visited:
                return False
            if crs in done:
                return True
            
            visited.add(crs)

            for nei in prevMap[crs]:
                if not dfs(nei):
                    return False
            
            visited.remove(crs)
            done.add(crs)
            res.append(crs)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return res

        

        