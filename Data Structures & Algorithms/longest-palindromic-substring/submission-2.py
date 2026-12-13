class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        currmax = 0
        maxstring = ""
        string = ""
        for i in range(n):
            k = 1
            string = s[i]
            while 0<=i-k and i+k<n and s[i-k]==s[i+k]:
                string = s[i-k]+string+s[i+k]
                k+=1
            if len(string)>currmax:
                maxstring = string
                currmax = len(string)
        for i in range(n-1):
            if s[i]!=s[i+1]:
                continue
            k = 1
            string = s[i]+s[i+1]
            while 0<=i-k and i+1+k<n and s[i-k]==s[i+1+k]:
                string = s[i-k]+string+s[i+1+k]
                k+=1
            if len(string)>currmax:
                maxstring = string
                currmax = len(string)
        return maxstring