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
        seen=set()
        while head :
            if head in seen:
                return True
            seen.add(head)
            head=head.next
        return False 
           
@# this way work becuse leetcode desgin the cycle so when you play seen way it 
# will check if there is a cycle linked list or not , 