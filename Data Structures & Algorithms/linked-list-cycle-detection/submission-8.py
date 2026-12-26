# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #  Approach 1
        # temp = {}
        # cur = head
        # while cur:
        #     if cur in temp:
        #         return True
        #     else:
        #         temp[cur] = 1
        #         cur = cur.next
        # return False
        # Approach 2
        if head == None:
            return False
        s = head
        f = head
        while f and f.next:
            f = f.next.next
            s = s.next
            if s == f:
                return True
        return False
        