# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        list1=[]
        list2=[]
        curr=head
        back=None
        og=head  # you much copy a og node list 
        # if you do like if back .val == head.val it will cause error
        # becuse curr= head and you use curr to remodifed the head in place which mean they share the same meoery same list  becuse curr = head what you can do is 
        # copy a head before you do reversed or replace etc .. 
        while og:
            list2.append(og.val)
            og=og.next    
        while curr :
            t=curr.next
            curr.next=back
            back=curr
            curr=t  
        while back and head:
            list1.append(back.val)
            back=back.next
          
    # you 
     
        
        for i in range(len(list1)):
            # print(list1)
            # print(list2)
            if list1[i] != list2[i] :
                return False

            
        return True 
