# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        def dfs(root: Optional[TreeNode], i:int = 0) -> None:
            if not root:
                return

            if len(res) == i:
                res.append([])

            res[i].append(root.val)    

            dfs(root.left, i+1)
            dfs(root.right, i+1)        


        #dfs(root, 0)
        
        def bfs(root: Optional[TreeNode]) -> None:
            if not root:
                return None

            q = deque([root])

            while q:
                level = []
                
                for i in range(len(q)):
                    curr = q.popleft()
                    if not curr:
                        continue
                   
                    level.append(curr.val)


                    q.append(curr.left)
                    q.append(curr.right)
                
                if level:
                    res.append(level)

        bfs(root)

        return res