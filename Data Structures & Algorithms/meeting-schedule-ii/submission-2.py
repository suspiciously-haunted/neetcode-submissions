"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted(i.start for i in intervals)
        end = sorted(i.end for i in intervals)
        maxrooms = 0
        curr = 0
        s = e = 0
        while s<len(intervals):
            while s<len(intervals) and start[s]<end[e]:
                curr+=1
                s+=1
                maxrooms = max(curr, maxrooms)
            e+=1
            curr-=1
        return maxrooms