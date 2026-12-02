"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:


        intervals.sort(key=lambda x: x.start)
        heap = []


        for i in intervals:
            if not heap:
                heapq.heappush(heap,i.end)
            else:
                curr = heapq.heappop(heap)
                if i.start >= curr:
                    heapq.heappush(heap,i.end)
                
                else:
                    heapq.heappush(heap,i.end)
                    heapq.heappush(heap,curr)
        

        return len(heap)
        


        