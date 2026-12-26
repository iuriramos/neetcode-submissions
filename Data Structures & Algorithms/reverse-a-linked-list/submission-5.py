# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse(prev, curr):
            if not curr:
                return prev
            # invert curr.next
            tail = reverse(curr, curr.next)
            # invert curr
            curr.next = prev
            return tail
            
        return reverse(None, head)

    '''
    test 1: None → None

    test 2: 1 → 1

    test 3: 1, 2 → 2, 1

    '''


        