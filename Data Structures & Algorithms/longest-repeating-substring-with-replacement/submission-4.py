class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0]*26
        result = 0
        i = 0
        size = 0
        currmax = 0
        while i+size < len(s):
            idx = ord(s[i + size]) - ord('A')
            freq[idx]+=1
            currmax = max(currmax, freq[idx])
            if size+1 - currmax>k:
                freq[ord(s[i])-ord('A')]-=1
                size-=1
                i+=1
            size+=1
            result = max(result, size)
        return result