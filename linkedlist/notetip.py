 Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def mergeTwoLists(self, l1, l2):
        f_head=ListNode() # this will copy a node object that has val=0 and next=none
        
        f_head is a variable that stores a reference (pointer) to that object
        The object = the actual dummy node (ListNode(val=0, next=None)).
        f_head = a variable pointing to that object.

        tail=f_head # this just the pointer do not change things
        tail.next=1 # this will change the linked list be come the f_head[0,1] this will do real work the make change
        only you do like something .next will update that object next value / 
        tail=tail.next #this move the pointer forward but does not change the linekd node itself 
        the reason why tail can update the f_head even tail just pointer is beucse ,but they point to the same object in memory (the dummy node).

tree and lined node just the desgin 
