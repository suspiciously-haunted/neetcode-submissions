"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = [i.start for i in intervals]
        end = [i.end for i in intervals]
        start.sort()
        end.sort()
        maxrooms = 0
        rooms = 0
        s, e = 0, 0
        while s<len(intervals) or e<len(intervals):
            while s<len(intervals) and start[s]<end[e]:
                rooms+=1
                s+=1
            maxrooms = max(maxrooms, rooms)
            rooms-=1
            e+=1
        return maxrooms