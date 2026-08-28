/**
 * Definition for singly-linked list.
 * type ListNode struct {
 *     Val int
 *     Next *ListNode
 * }
 */

func removeNthFromEnd(head *ListNode, n int) *ListNode {
    	var length int
	curr := head
	for curr != nil {
		length++
		curr = curr.Next
	}

	if n == length {
		tmp := head.Next
		head.Next = nil
		return tmp
	}

	var prev *ListNode
	curr = head
	i := 1
	for curr != nil {
		if length-i+1 == n {
			tmp := curr.Next
			curr.Next = nil
			prev.Next = tmp
			break
		}

		prev = curr
		curr = curr.Next
		i++
	}

	return head
}
