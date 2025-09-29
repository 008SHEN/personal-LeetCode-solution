# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def mergeTwoLists(self, l1, l2):



        dummy = ListNode()   # this = static pointer (never moves). 
        # make sure it always points the beginning so tail will change by each time pointer move which is dynamic which why we use tail = dummy 
        # this dummy just the placeholder  dummy → [0 | None]
        #this call the inside init method , to create a node 
        # we must have node to do it # node is thing that has vaule/ pointer 
        #so fake = ListNode() is saying fake= val=0 next= none defult
        tail = dummy         # tail keeps track of last node in merged list

        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next  # move tail forward

        # attach the rest
        if l1:
            tail.next = l1
        else:
            tail.next = l2
       
        return dummy.next   # skip dummy beucse dummy is start at 0 / next
        # We skip the fake 0 and start at the real first node of the merged list
        # which should start at 1  beucse l1 first val is 1 dummy just palce holder


            
            

