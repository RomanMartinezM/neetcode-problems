# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        while current and current.next != None:
            prev = current
            next = current.next
            current.next = current
            current = next
        
        current.next = prev
        aux_current = current
        i=1
        while current:
            if i == n: 
                prev.next = current.next
                break 
            prev = current
            current = current.next
            i += 1

        while aux_current and aux_current.next != None:
            prev = aux_current
            next = aux_current.next
            aux_current.next = aux_current
            aux_current = next

        aux_current.next = prev
        head = aux_current
        return head