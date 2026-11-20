class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        s.strip()
        res = ""
        for ch in s:
            res+=ch.lower() if ch.isalnum() else ""
        r = len(res)
        for i in range(r//2):
            if res[i]!=res[r-i-1]:
                return False
        return True