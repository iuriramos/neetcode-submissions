# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        tail: Optional[ListNode] = None

        def reverse(prev, curr):
            nonlocal tail
            if not curr:
                tail = prev
                return 
            # invert curr.next
            reverse(curr, curr.next)
            # invert curr
            curr.next = prev
            
        reverse(None, head)
        return tail

    '''
    test 1: None → None

    test 2: 1 → 1

    test 3: 1, 2 → 2, 1

    '''


        