class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [-1]*(len(s)+1)
        def dfs(i):
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0
            if dp[i]>=0: return dp[i]
            dp[i] = dfs(i + 1)
            if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                dp[i] += dfs(i + 2)
            return dp[i]
        return dfs(0)