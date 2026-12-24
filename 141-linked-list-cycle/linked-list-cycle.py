# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """
        x = head
        y = head
        while y is not None and y.next is not None:
            x = x.next
            y = y.next.next
            if(x == y):
                return True
        return False        
        