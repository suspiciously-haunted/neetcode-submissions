class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        removed = 0
        prev_e = intervals[0][1]
        for s, e in intervals[1:]:
            if s<prev_e:
                removed+=1
                prev_e = min(prev_e, e)
            else:
                prev_e = e
        return removed