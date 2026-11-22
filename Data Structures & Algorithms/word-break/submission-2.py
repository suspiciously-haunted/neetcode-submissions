class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        cache = [None]*n

        def match(i):
            if i==n:
                return True
            if cache[i] is not None:
                return cache[i]
            for word in wordDict:
                if s.startswith(word, i):
                    if match(i + len(word)):
                        cache[i] = True
                        return True
            cache[i] = False
            return False
        return match(0)