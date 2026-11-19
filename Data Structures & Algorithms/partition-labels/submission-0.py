class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        letters = {}
        for i, char in enumerate(s):
            letters[char]=i
        result = []
        start = 0
        end = 0
        for i, char in enumerate(s):
            end = max(end, letters[char])
            if i==end:
                result.append(i - start+1)
                start = i+1
        return result