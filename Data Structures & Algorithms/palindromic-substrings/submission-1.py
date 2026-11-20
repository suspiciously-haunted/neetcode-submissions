class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        n = len(s)
        for i in range(n):
            k = 0
            while i-k>=0 and i+k<n:
                if s[i-k]!=s[i+k]:
                    break
                k+=1
                res+=1
        for i in range(n):
            k = 0
            if i+1<n:
                if s[i]!=s[i+1]:
                    continue
            while i-k>=0 and i+k+1<n:
                if s[i-k]!=s[i+k+1]:
                    break
                k+=1
                res+=1
        return res
        