# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        curr = root 

        while curr:
            if p.val > curr.val and q.val > curr.val: #If both the values are greater go to right
                curr = curr.right
            elif p.val < curr.val and q.val < curr.val: #If both the values are less than curr, go to left
                curr = curr.left
            else :
                return curr #Here exactly split will occur, hence we can get the lowest value at this point