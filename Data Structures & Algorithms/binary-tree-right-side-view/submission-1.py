# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        
        if not root:
            return res
        
        q = deque([root])

        while q:
            visible_node = 0
            
            for _ in range(len(q)):
                curr = q.popleft()
                
                if curr:
                    visible_node = curr.val
                
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)

            if visible_node:
                res.append(visible_node)

        return res