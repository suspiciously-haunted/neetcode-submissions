class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = []
        curr_s, curr_e = intervals[0]
        for s, e in intervals:
            if curr_e < s:
                result.append([curr_s, curr_e])
                curr_s, curr_e = s, e
            else:
                curr_e = max(curr_e, e)
        result.append([curr_s, curr_e])
        return result