class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def freq(string):
            return tuple(sorted(Counter(string).items()))
        res = defaultdict(list)
        for string in strs:
            f = freq(string)
            res[f].append(string)
        return list(res.values())
