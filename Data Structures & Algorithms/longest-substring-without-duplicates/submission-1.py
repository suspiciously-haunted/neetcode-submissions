class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        l, r = 0, 0
        seen = set(s[0])
        res = 1
        while r<len(s)-1 and l <= r:
            r+=1
            if s[r] not in seen:
                res = max(res, r-l+1)
            else:
                while s[r] in seen:
                    seen.remove(s[l])
                    l+=1
            seen.add(s[r])
        return res
                