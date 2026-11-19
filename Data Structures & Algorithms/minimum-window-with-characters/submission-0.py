from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""
        need = Counter(t)
        missing = len(need)
        window = Counter()
        best = (float("inf"), 0, 0)
        l = 0

        for r, ch in enumerate(s):
            if ch in need:
                window[ch] += 1
                if window[ch] == need[ch]:
                    missing -= 1

            while missing == 0:
                if r - l + 1 < best[0]:
                    best = (r - l + 1, l, r)
                left = s[l]
                if left in need:
                    if window[left] == need[left]:
                        missing += 1
                    window[left] -= 1
                l += 1

        return "" if best[0] == float("inf") else s[best[1]:best[2] + 1]