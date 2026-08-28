# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, root: Optional[ListNode]) -> ListNode:
        if not root:
            return

        curr = root
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev

            prev = curr
            curr = nxt
        
        return prev
    
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        
        # 2,4,6,8
        # 2,8,6,4
        # 2,8,4,6
        
        curr = head
        while curr:
            fast = curr.next
            curr.next = self.reverse(fast)
            curr = curr.next