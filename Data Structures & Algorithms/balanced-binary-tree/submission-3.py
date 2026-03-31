# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
At each node, we will have to find out the left sub tree and right sub tree height and find out
abs difference, if it is greater than 1 then return false, else return 1 + max(left sub and right sub)

TC : O(n)
SC : O(n)
"""
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = [True] #global variable

        if not root: 
            return balanced[0]

        def helper(node):

            leftSubTreeHeight,rightSubTreeHeight = -1,-1
            #child nodes
            if node.left :
                leftSubTreeHeight = helper(node.left)

            if balanced[0] is False:
                return 0

            if node.right :
                rightSubTreeHeight = helper(node.right)
            
            #postorder work
            if abs(leftSubTreeHeight - rightSubTreeHeight) > 1:
                balanced[0] = False
                return 0
            
            return 1 + max(leftSubTreeHeight,rightSubTreeHeight)
        helper(root)
        return balanced[0]

