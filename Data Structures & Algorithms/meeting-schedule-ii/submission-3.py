"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = [interval.start for interval in intervals]
        end = [interval.end for interval in intervals]
        start.sort()
        end.sort()
        count = 0
        maxcount = 0
        s, e = 0, 0
        while s<len(start) or e<len(end):
            while s<len(start) and start[s]<end[e]:
                count+=1
                s+=1
            maxcount = max(maxcount, count)
            e+=1
            count-=1
        return maxcount