class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        print(intervals)
        removed = 0
        prev_e = None
        for s, e in intervals:
            if prev_e and s<prev_e:
                removed+=1
                continue
            prev_e = e
        return removed