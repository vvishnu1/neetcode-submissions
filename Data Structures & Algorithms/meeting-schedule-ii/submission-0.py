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
        intervals.sort(key = lambda interval: interval.start)
        min_heap = []
        for i in intervals:
            if not min_heap:
                heapq.heappush(min_heap, i.end)
            elif min_heap[0] > i.start:
                heapq.heappush(min_heap, i.end)
            else:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, i.end)
        
        return len(min_heap)

            
        
        


        