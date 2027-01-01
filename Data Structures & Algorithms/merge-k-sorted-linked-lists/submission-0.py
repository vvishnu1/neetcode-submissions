# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = ListNode()
        cur = dummy
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))
        
        while heap:
            val, index, reference = heapq.heappop(heap)
            cur.next = reference
            if reference.next:
                heapq.heappush(heap, (reference.next.val, index, reference.next))
            
            cur = reference
        
        
        return dummy.next
        