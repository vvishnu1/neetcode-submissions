
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        heap = []
        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
        
        for key, value in counter.items():
            if len(heap) < k:
                heapq.heappush(heap, (value, key))
            else:
                heapq.heappushpop(heap, (value, key))
        
        return [value for key, value in heap]
        