/**
 * Definition for a Node.
 * type Node struct {
 *     Val int
 *     Next *Node
 *     Random *Node
 * }
 */

func copyRandomList(head *Node) *Node {
    nodes := map[*Node]*Node{
        nil:nil,
    }

    curr := head
    for curr != nil {
        nodes[curr] = &Node{Val: curr.Val}
        curr = curr.Next
    }

    curr = head
    for curr != nil {
        nodeCopy := nodes[curr]
        nodeCopy.Random = nodes[curr.Random]
        nodeCopy.Next =  nodes[curr.Next]

        curr = curr.Next
    }

    return nodes[head]
}
