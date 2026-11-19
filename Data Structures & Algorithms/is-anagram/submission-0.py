class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def freq(s):
            f = [0]*26
            for ch in s:
                f[ord(ch)-ord('a')]+=1
            return f
        return freq(s)==freq(t)