# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        prev = None
        forw = None
        while cur:
            forw = cur.next
            cur.next = prev
            prev = cur
            cur = forw
        head = prev
        # print(cur, prev, forw)
        return head

        