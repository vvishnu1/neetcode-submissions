class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
       nextMap = {}
       nextMap = {i : [] for i in range(numCourses)}
       dependencies = [0] * numCourses
       taken = 0
       queue = deque()
       for crs, pre in prerequisites:
            nextMap[pre].append(crs)
            dependencies[crs] += 1
        
       for i in range(numCourses):
            if dependencies[i] == 0:
                queue.append(i)
        
       while queue:
            crs = queue.popleft()
            taken += 1
            for nxt in nextMap[crs]:
                dependencies[nxt] -= 1
                if dependencies[nxt] == 0:
                    queue.append(nxt)
        
       return taken == numCourses
            
