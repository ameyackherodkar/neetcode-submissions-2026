# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    


    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #Edge Cases : 
        #1. Null Subtree is subtree of root = TRUE
        #2. root is empty and subRoot is not empy = FALSE
        #3. subRoot is empty and is it part of root tree = TRUE (as null tree is subroot of root tree)

        if not subRoot : return True
        if not root : return False

        if self.sameTree(root,subRoot):
            return True

        return (self.isSubtree(root.left,subRoot) or 
        self.isSubtree(root.right,subRoot))

        
    def sameTree(self, s , t):
        #Edge Cases
        #1. Both Trees are null = they are same = TRUE
        #2. Both Trees initial values are same but 
        #    there is an extra node at the end for ex : 3 connected to5 in subroot = FALSE
        if not s and not t:
            return True
        
        if s and t and s.val == t.val:
            return (self.sameTree(s.left,t.left) and self.sameTree(s.right,t.right))

        return False

             

        