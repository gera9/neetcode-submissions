# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def helper(root: Optional[TreeNode]) -> list:
            if not root:
                return [True, 0]

            l = helper(root.left)
            r = helper(root.right)
            is_balanced =  (l[0] and r[0]) and (abs(l[1] - r[1]) < 2)
            return [is_balanced, max(l[1], r[1])+1]

        return helper(root)[0]

        