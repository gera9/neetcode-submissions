# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        l = head
        r = l.next
        while l:
            i = 1
            while r and i <= 3:
                if l.val == r.val:
                    return True

                i+=1
                r = r.next
            
            l = l.next
        
        return False