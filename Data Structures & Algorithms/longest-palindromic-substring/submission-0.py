class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        currmax = 0
        string = ""
        for i in range(n):
            k = 0
            while i-k>=0 and i+k<n:
                if s[i-k]!=s[i+k]:
                    break
                k+=1
            length = 2*k-1
            if length>currmax:
                string = s[i-k+1:i+k]
                currmax = length
        for i in range(n):
            k = 0
            if i+1<n:
                if s[i]!=s[i+1]:
                    continue
            while i-k>=0 and i+k+1<n:
                if s[i-k]!=s[i+k+1]:
                    break
                k+=1
            length = 2*k
            if length>currmax:
                string = s[i-k+1:i+k+1]
                currmax = length
        return string
        

