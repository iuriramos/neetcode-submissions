# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        prev, curr = head, head.next
        prev.next = None
        while curr:
            next_ = curr.next
            curr.next = prev
            prev, curr = curr, next_
        return prev

    '''
    test 1: None → None

    test 2: 1 → 1
        p, c = 1, None

    test 3: 1 → 2  →  2 → 1
        p, c = 1, 2
        n = None
        p, c = 2, None
    ''' 

        