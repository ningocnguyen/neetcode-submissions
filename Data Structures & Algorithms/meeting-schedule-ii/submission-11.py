"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # min rooms = max concurrent meetings
        cur = 0
        n=len(intervals)
        res = 0
        i,j = 0,0
        starts = sorted([interval.start for interval in intervals])
        ends = sorted([interval.end for interval in intervals])

        while i<n and j<n:
            if starts[i] < ends[j]:
                cur+=1
                i+=1
                res = max(cur, res)
            else:
                cur-=1
                j+=1
          
        return res

        # 0 5 10 15 20 40
        # 1 2  1  2  1  0
        # [0,5,15]
        # [10,20,40]