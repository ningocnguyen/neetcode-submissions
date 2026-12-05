# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next or k == 0:
            return head
        tail = head
        n=1

        while tail.next:
            tail = tail.next
            n+=1
        
        steps = k%n
        if steps == 0:
            return head
        
        tail.next = head
        new_tail = head
        
        for i in range(n-steps-1):
            new_tail = new_tail.next
        
        new_head = new_tail.next
        new_tail.next = None

        return new_head






        
        

