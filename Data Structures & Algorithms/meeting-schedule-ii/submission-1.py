"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        counter = 0
        max_seen = 0
        s, e = 0, 0
        while s<len(start):
            if start[s]<end[e]:
                counter+=1
                s+=1
                max_seen = max(max_seen, counter)
            else:
                counter-=1
                e+=1
        return max_seen