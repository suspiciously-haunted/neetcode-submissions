class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0]*26
        currmax = 0
        left = 0
        ans = 0
        for right in range(len(s)):
            freq[ord(s[right])-ord('A')]+=1
            currmax = max(currmax, freq[ord(s[right])-ord('A')])
            while right - left + 1 - currmax > k:
                freq[ord(s[left])-ord('A')]-=1
                left+=1
            ans = max(ans, right - left + 1)
        return ans