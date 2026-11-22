class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        row, col = len(matrix), len(matrix[0])
        result = []
        t, b = 0, row-1
        l, r = 0, col-1
        while r>=l and b>=t:
            for j in range(l, r+1):
                result.append(matrix[t][j])
            t+=1
            for i in range(t, b+1):
                result.append(matrix[i][r])
            r-=1
            if t<=b:
                for j in range(r, l-1, -1):
                    result.append(matrix[b][j])
                b-=1
            if l<=r:
                for i in range(b, t-1, -1):
                    result.append(matrix[i][l])
                l+=1
        return result