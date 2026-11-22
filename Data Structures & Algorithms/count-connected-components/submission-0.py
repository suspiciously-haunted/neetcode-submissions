class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        res = n
        parent = [i for i in range(n)]
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if parent[rootY] == rootX:
                return False
            if rootX != rootY:
                parent[rootY] = rootX
                return True
            return False
        for x, y in edges:
            if union(x, y):
                res-=1
        return res
