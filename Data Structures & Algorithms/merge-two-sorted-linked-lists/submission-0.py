# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        if list1 == None and list2 == None:
            return None
        elif list1 == None and list2:
            cur = list2
            list2 = list2.next
        elif list2 == None and list1:
            cur = list1
            list1 = list1.next
        elif list1.val < list2.val:
            cur = list1
            list1 = list1.next
        else:
            cur = list2
            list2 = list2.next
        head = cur
        while list1 or list2:
            if list1 == None and list2:
                cur.next = list2
                cur = cur.next
                list2 = list2.next
            elif list2 == None and list1:
                cur.next = list1
                cur = cur.next
                list1 = list1.next
            elif list1.val < list2.val:
                cur.next = list1
                cur = cur.next
                list1 = list1.next
            else:
                cur.next = list2
                cur = cur.next
                list2 = list2.next
        return head

        