class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = {n:0 for n in range(numCourses)}
        for post, pre in prerequisites:
            indegrees[post]+=1
        queue = deque(c for c, degree in indegrees.items() if degree==0)
        result = []
        while queue:
            c = queue.popleft()
            result.append(c)
            for post, pre in prerequisites:
                if pre==c:
                    indegrees[post]-=1
                    if indegrees[post]==0:
                        queue.append(post)      
        return result if len(result)==numCourses else []