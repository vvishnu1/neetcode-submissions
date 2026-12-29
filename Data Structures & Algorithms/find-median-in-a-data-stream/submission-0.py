class MedianFinder:

    def __init__(self):
        small_heap = []
        large_heap = []
        self.small_heap = small_heap
        self.large_heap = large_heap
        
        
    def addNum(self, num: int) -> None:
        small_heap = self.small_heap
        large_heap = self.large_heap
        heapq.heappush(small_heap, -num)
        if small_heap and large_heap and -small_heap[0] > large_heap[0]:
            num = heapq.heappop(small_heap)
            num = -num
            heapq.heappush(large_heap, num)
        
        if len(small_heap) > len(large_heap) + 1:
            num = heapq.heappop(small_heap)
            num = -num
            heapq.heappush(large_heap, num)
        
        if len(large_heap) > len(small_heap) + 1:
            num = heapq.heappop(large_heap)
            num = -num
            heapq.heappush(small_heap, num)
        
    def findMedian(self) -> float:
        small_heap = self.small_heap
        large_heap = self.large_heap
        if len(small_heap) > len(large_heap):
            num = small_heap[0]
            num = -num
            return num
        if len(large_heap) > len(small_heap):
            num = large_heap[0]
            return num
        
        return (-small_heap[0] + large_heap[0]) / 2
        
        
        
        