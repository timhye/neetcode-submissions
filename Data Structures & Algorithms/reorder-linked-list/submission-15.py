# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        slow, fast = head, head
        while fast.next is not None and fast.next.next is not None:
            fast = fast.next.next
            slow = slow.next
        
        
        second = slow.next
        slow.next = None

        prev, next = None, None

        while second is not None:
            next = second.next
            second.next = prev
            prev = second
            second = next
        


        tmp = head

        while prev is not None:
            tnext = tmp.next
            pnext = prev.next
            tmp.next = prev
            prev.next = tnext
            prev = pnext
            tmp = tnext
        



        # first half    head()--------------()slow   