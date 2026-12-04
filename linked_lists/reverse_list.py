#Problem: Reverse Linked List

# Time & Space Complexity
# Time complexity: O(n). Where n is the number of nodes.
# Space complexity: O(1). Since no extra space is required.



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None
        
        while current != None:
            aux_next = current.next
            current.next = prev
            prev = current
            current = aux_next

        return prev


        