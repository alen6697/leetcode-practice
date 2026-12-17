# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        """
        :type root: TreeNode
        :rtype: bool
        """
        if root == None:
            return True
        
        inorder = []
        self.traverse(root, inorder)

        for i in range(len(inorder) - 1):
            if inorder[i + 1] <= inorder[i]:
                return False
            
        return True
        
    def traverse(self, root, inorder):
        if root == None:
            return
        
        self.traverse(root.left, inorder)
        inorder.append(root.val)
        self.traverse(root.right, inorder)



# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.previous = TreeNode(-sys.maxsize)

        return self.traverse_tree(root)

    def traverse_tree(self, node):
        if not node:
            return True

        left = self.traverse_tree(node.left)
        if not left:
            return False

        mid = True if self.previous.val < node.val else False
        self.previous = node
        if not mid:
            return False
        
        right = self.traverse_tree(node.right)
        
        return left and mid and right
