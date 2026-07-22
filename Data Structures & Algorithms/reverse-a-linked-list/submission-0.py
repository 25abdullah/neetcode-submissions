# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None 
        curr = head 
        while curr is not None:
            next_value = curr.next #save next node since we are rewriting the pointer
            curr.next = prev #point current node's next to prev
            prev = curr #going into next iteration, we want to make previous our current
            curr = next_value 
        head = prev 
        return head 
