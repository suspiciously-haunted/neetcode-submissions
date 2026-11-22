class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        t1, t2 = len(text1), len(text2)
        dp = [[-1]*t2 for _ in range(t1)]
        def get(i, j):
            if i>=t1 or j>=t2: return 0
            if dp[i][j]>=0: 
                return dp[i][j]
            if text1[i]==text2[j]:
                dp[i][j] = 1+get(i+1, j+1)
            else:
                dp[i][j] = max(get(i+1, j), get(i, j+1))
            return dp[i][j]
        return get(0, 0)