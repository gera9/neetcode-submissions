# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = None
        l1, l2, dummy = list1, list2, res

        while l1 and l2:
            while (l1 and l2) and l1.val == l2.val:
                if not dummy:
                    res = ListNode(l1.val)
                    dummy = res
                else:
                    dummy.next = ListNode(l1.val)
                    dummy = dummy.next
                dummy.next = ListNode(l2.val)
                dummy = dummy.next

                l1 = l1.next
                l2 = l2.next

            while (l1 and l2) and l1.val < l2.val:
                if not dummy:
                    res = ListNode(l1.val)
                    dummy = res
                else:
                    dummy.next = ListNode(l1.val)
                    dummy = dummy.next
                l1 = l1.next

            while (l1 and l2) and l2.val < l1.val:
                if not dummy:
                    res = ListNode(l2.val)
                    dummy = res
                else:
                    dummy.next = ListNode(l2.val)
                    dummy = dummy.next
                l2 = l2.next
            
        while l1:
            if not dummy:
                res = ListNode(l1.val)
                dummy = res
            else:
                dummy.next = ListNode(l1.val)
                dummy = dummy.next
            l1=l1.next

        while l2:
            if not dummy:
                res = ListNode(l2.val)
                dummy = res
            else:
                dummy.next = ListNode(l2.val)
                dummy = dummy.next
            l2=l2.next

        return res