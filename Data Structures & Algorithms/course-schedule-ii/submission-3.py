class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        nextMap = {}
        nextMap = {i: [] for i in range(numCourses)}
        dependencies = [0] * numCourses
        res = []
        queue = deque()
        for crs, pre in prerequisites:
            nextMap[pre].append(crs)
            dependencies[crs] += 1
        
        for i in range(numCourses):
            if dependencies[i] == 0:
                queue.append(i)
        
        while queue:
            crs = queue.popleft()
            res.append(crs)
            for nxt in nextMap[crs]:
                dependencies[nxt] -= 1
                if dependencies[nxt] == 0:
                    queue.append(nxt)
        
        return res if len(res) == numCourses else []
            

            


