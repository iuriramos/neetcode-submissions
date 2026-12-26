# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        '''
             1, 2
          p, c, n 
             p, c, n
                p, c, n

        

            1, 2, 3
            p, c, n
               p, c, n
                  p, c, n
        '''
        prev, curr = None, head
        while curr:
            prev, curr.next, curr = curr, prev, curr.next
        return prev
        


        