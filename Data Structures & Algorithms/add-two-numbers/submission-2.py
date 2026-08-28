# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr_l1, curr_l2 = l1, l2
        res, res_ptr = None, None

        carry = 0
        while curr_l1 and curr_l2:
            total = (curr_l1.val + curr_l2.val) + carry
            carry = total//10

            new_node = ListNode(total%10)
            if not res_ptr:
                res = new_node
                res_ptr = res
            else:
                res_ptr.next = new_node
                res_ptr = res_ptr.next
            
            curr_l1 = curr_l1.next
            curr_l2 = curr_l2.next
        

        while curr_l1:
            total = curr_l1.val + carry
            carry = total//10
            
            res_ptr.next = ListNode(total%10)
            res_ptr = res_ptr.next

            curr_l1 = curr_l1.next
        
        while curr_l2:
            total = curr_l2.val + carry
            carry = total//10
            
            res_ptr.next = ListNode(total%10)
            res_ptr = res_ptr.next

            curr_l2 = curr_l2.next
        
        if carry:
            res_ptr.next = ListNode(carry)
        
        """
              1 1 1 1 1 1 1
            8 9 9 9 0 0 0
        """
        
        return res