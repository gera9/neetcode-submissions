/**
 * Definition for singly-linked list.
 * type ListNode struct {
 *     Val int
 *     Next *ListNode
 * }
 */

func mergeTwoLists(list1 *ListNode, list2 *ListNode) *ListNode {
    if list1 == nil {
		return list2
	}

	if list2 == nil {
		return list1
	}

	res := &ListNode{}

	currL1 := list1
	currL2 := list2
	resCurr := res
	for currL1 != nil && currL2 != nil {
		nxtL1 := currL1.Next
		nxtL2 := currL2.Next

		if currL1.Val == currL2.Val || currL1.Val < currL2.Val {
			currL1.Next = nil
			resCurr.Next = currL1
			currL1 = nxtL1
		} else {
			currL2.Next = nxtL1
			resCurr.Next = currL2
			currL2 = nxtL2
		}

		resCurr = resCurr.Next
	}

	for currL1 != nil {
		resCurr.Next = currL1
		currL1 = currL1.Next
		resCurr = resCurr.Next
	}

	for currL2 != nil {
		resCurr.Next = currL2
		currL2 = currL2.Next
		resCurr = resCurr.Next
	}

	return res.Next
}
