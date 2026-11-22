class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            graph[course].append(prereq)
        visited = set()
        path = set()
        def dfs(i):
            path.add(i)
            for neighbour in graph[i]:
                if neighbour in path:
                    return True
                if neighbour in visited:
                    continue
                else:
                    if dfs(neighbour):
                        return True
            path.remove(i)
            visited.add(i)
            return False
        for n in range(numCourses):
            if dfs(n):
                return False
        return True