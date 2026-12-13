class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        n = len(s)
        for i in range(n):
            k = 0
            while 0<=i-k and i+k<n:
                if s[i-k]!=s[i+k]:
                    break
                k+=1
                res+=1
        for i in range(n-1):
            if s[i]!=s[i+1]:
                continue
            k = 0
            while 0<=i-k and i+k+1<n:
                if s[i-k]!=s[i+1+k]:
                    break
                k+=1
                res+=1
        return res