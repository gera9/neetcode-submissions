# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0

        curr = head
        while curr:
            length += 1
            curr = curr.next

        prev = None
        curr = head
        i = 1
        while curr:
            if abs(i-length-1) == n:
                tmp = curr.next
                curr.next = None

                if prev:
                    prev.next = tmp
                else:
                    curr = tmp
                    return curr

                return head

            prev = curr
            curr = curr.next
            i += 1

        return head