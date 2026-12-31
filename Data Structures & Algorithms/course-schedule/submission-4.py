class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for post, pre in prerequisites:
            graph[post].append(pre)
        path = set()
        visited = set()
        def dfs(n):
            if n in path:
                return False
            if n in visited:
                return True
            path.add(n)
            for neighbour in graph[n]:
                if not dfs(neighbour):
                    return False
            path.remove(n)
            visited.add(n)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True