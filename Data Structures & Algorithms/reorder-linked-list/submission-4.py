# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # spliting
        mid = head
        last = head
        while last.next and last.next.next:
            mid = mid.next
            last = last.next.next
        lft = mid.next
        mid.next = None

        # reverse
        rev = None
        # nxt = None
        while lft:
            nxt = lft.next
            lft.next = rev
            rev = lft
            lft = nxt

        # merging two list
        cur = head
        while rev :
            temp = cur.next
            temp2 = rev.next
            cur.next = rev
            cur.next.next = temp
            rev = temp2
            cur = cur.next.next


