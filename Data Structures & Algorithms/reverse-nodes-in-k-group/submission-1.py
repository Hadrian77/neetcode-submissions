# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:



        # seperate groups - while loop, stop when you find group
        # reverse group - reverse group recursively, we need to start from the bottom
        # relink group - starting from the bottom
        
        group = k
        cur = head
        while cur and group > 0:
            cur = cur.next
            group -= 1 
        
        

        if group == 0:
            end = self.reverseKGroup(cur,k)
            prev,cur = end,head
            
        
            while group < k:
                
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp
                group += 1
            
            return prev
        
        else:
            
            return head

        

        
        

        