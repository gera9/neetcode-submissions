# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def helper(root: Optional[TreeNode]) -> int:
            if not root:
                return 0 

            return max(helper(root.left) + 1, helper(root.right) + 1)

        total = helper(root)

        res = [None] * total

        def helper2(root: Optional[TreeNode], i:int = 0) -> None:
            if not root:
                return 

            if not res[i]:
                res[i] = [root.val]
            else:
                res[i].append(root.val)

            helper2(root.left, i+1)
            helper2(root.right, i+1)

        helper2(root)  

        return res