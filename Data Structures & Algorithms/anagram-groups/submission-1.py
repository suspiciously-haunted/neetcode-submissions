from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        values = dict()
        for string in strs:
            s = tuple(sorted(Counter(string).items()))
            if s not in values:
                values[s] = []
            values[s].append(string)
        return list(values.values())