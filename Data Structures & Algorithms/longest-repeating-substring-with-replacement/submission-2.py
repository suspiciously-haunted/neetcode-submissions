class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        freq = {i:0 for i in range(26)}
        length = 0
        while l<=r and r<len(s):
            freq[ord(s[r])-65]+=1
            while (sum(freq.values()) - max(freq.values()))>k:
                freq[ord(s[l])-65]-=1
                l+=1
            length = max(length, r-l+1)
            r+=1
        return length