class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for post, pre in prerequisites:
            graph[post].append(pre)
        path = set()
        visited = set()
        def dfs(i):
            if i in path:
                return False
            if i in visited:
                return True
            path.add(i)
            for nei in graph[i]:
                if not dfs(nei):
                    return False
            path.remove(i)
            visited.add(i)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
