class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq = {}
        for ch in t:
            freq[ch] = freq.get(ch, 0) + 1
        missing = len(t)
        left = 0
        start = 0
        minlen = float('inf')
        for right in range(len(s)):
            ch = s[right]
            if ch in freq:
                if freq[ch] > 0:
                    missing -= 1
                freq[ch] -= 1
            while missing == 0:
                if right - left + 1 < minlen:
                    minlen = right - left + 1
                    start = left
                leftchar = s[left]
                if leftchar in freq:
                    freq[leftchar] += 1
                    if freq[leftchar] > 0:
                        missing += 1
                left += 1
        return "" if minlen == float('inf') else s[start:start + minlen]