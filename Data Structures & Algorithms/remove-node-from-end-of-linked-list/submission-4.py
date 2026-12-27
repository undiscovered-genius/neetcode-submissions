# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = ListNode(0)
        temp.next = head
        cur = temp
        if head.next == None:
            head = None
            return None
        for i in range(n,-1,-1):
            cur = cur.next

        srt = temp
        while cur:
            srt = srt.next
            cur = cur.next
        srt.next = srt.next.next
        head = temp.next
        temp.next = None
        return head
        