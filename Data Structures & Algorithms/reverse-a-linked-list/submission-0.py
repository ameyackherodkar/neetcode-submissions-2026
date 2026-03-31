# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

"""
Approach 1: Brute Force, run while loop and copy the nodes into an array, run a for loop starting from last element in array and create LL and return the new head.
TC:O(n), SC:O(n)
Approach 2a : Iterative using two pointer, TC:O(n), SC:O(1)
Approach 2b : Recursive but not better than 2a as an extra space of O(n) is required for recursive call stack.
"""
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #Approach 1
        # rev_arr = []
        # while head:
        #     rev_arr.append(head.val)
        #     head = head.next
        
        # dummy = ListNode(-1)
        # curr = dummy
        # for i in range(len(rev_arr)-1,-1,-1):
        #     node = ListNode(rev_arr[i])
        #     curr.next = node
        #     curr = curr.next

        # return dummy.next

        #Approach 2a
        prev,curr = None, head

        while curr :
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev

        #Approach 2b :
        # if not head: 
        #     return None

        # newHead = head
        # if head.next:
        #     newHead = self.reverseList(head.next)
        #     head.next.next = head
        # head.next = None

        # return newHead

