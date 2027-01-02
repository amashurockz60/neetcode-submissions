# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        return self.invertNode(root)
    
    def invertNode(self, node: TreeNode):
        if(not node or (not node.left and not node.right)):
            return node
        
        left, right = None, None
        if(node.left):
            left = self.invertNode(node.left)
        if(node.right):
            right = self.invertNode(node.right)
        node.left, node.right = node.right, node.left
        return node