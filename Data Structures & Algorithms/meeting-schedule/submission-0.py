"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        for i, interval in enumerate(intervals):
            s, e = interval.start, interval.end
            if i>0:
                prevs, preve = intervals[i-1].start, intervals[i-1].end
                if preve>s:
                    return False
        return True
