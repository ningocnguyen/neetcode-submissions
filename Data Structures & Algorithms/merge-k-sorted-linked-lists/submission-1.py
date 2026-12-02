# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # T: O(Nlogk) --> N nodes across 3 lists for min heap of size k
        # S: O(k) for min heap
        heap = []

        for idx, listnode in enumerate(lists):
            if listnode:
                heapq.heappush(heap, (listnode.val, idx, listnode))

        dummy = ListNode(0)
        cur = dummy
        while heap:
            val, idx, listnode = heapq.heappop(heap)
            cur.next = listnode
            cur = cur.next
            if listnode.next:
                heapq.heappush(heap, (listnode.next.val, idx, listnode.next))

        return dummy.next
