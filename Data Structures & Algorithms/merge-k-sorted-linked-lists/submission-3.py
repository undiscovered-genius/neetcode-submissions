# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:  
    def mergeTwoList(self, temp: Optional[ListNode], temp2: Optional[ListNode]) -> Optional[ListNode]:
        final = None
        if temp2 == None:
            head = temp
            return temp
        elif temp == None and temp2 != None:
            temp = temp2
            head = temp2
            return temp2
        if temp2.val > temp.val:
            head = temp
            final = temp
            temp = temp.next
        else:
            head = temp2
            final = temp2
            temp2 = temp2.next
        while temp and temp2:
            if temp.val > temp2.val:
                final.next = temp2
                final = final.next
                temp2 = temp2.next
            else:
                final.next = temp
                final = final.next
                temp = temp.next
        
        final.next = temp or temp2

        temp = head
        return head

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == []:
            return None
        elif len(lists) == 1:
            return lists[0]
        else:
            while len(lists) > 1:
                merge_lists = []
                for i in range(0, len(lists),2):
                    temp = lists[i]
                    temp2 = lists[i+1] if (i+1) < len(lists) else None
                    merge_lists.append(self.mergeTwoList(temp,temp2))
                lists = merge_lists
                
        return lists[0]

