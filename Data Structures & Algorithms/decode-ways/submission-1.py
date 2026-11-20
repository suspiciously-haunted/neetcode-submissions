class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1]*(n+1)
        dp[0] = 1
        def get(i):
            if i == 0:
                return 1
            if i < 0 or i > n:
                return 0
            if dp[i]>=0: 
                return dp[i]
            dp[i] = 0
            if s[i-1] != '0':
                dp[i] = get(i-1)
            if i >= 2 and 10 <= int(s[i-2:i]) <= 26:
                dp[i]+= get(i-2)
            return dp[i]
        return get(n)