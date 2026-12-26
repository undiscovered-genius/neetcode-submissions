class ListNode:
    def __init__(self, val=0):
        self.prev = None
        self.val = val
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        if self.size <= index:
            return -1
        cur = self.head
        for i in range(index):
            if cur == None:
                return -1
            cur = cur.next
        return cur.val
        

    def addAtHead(self, val: int) -> None:
        if self.head == None:
            self.head = ListNode(val)
            self.tail = self.head
            self.size = 1
        else:
            cur = ListNode(val)
            self.head.prev = cur
            cur.next = self.head
            self.head = cur
            self.size += 1
        

    def addAtTail(self, val: int) -> None:
        if self.head == None:
            self.head = ListNode(val)
            self.tail = self.head
            self.size = 1
        else:
            cur = ListNode(val)
            cur.prev = self.tail
            self.tail.next = cur
            self.tail = cur
            self.size += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        if self.size < index:
            return None
        elif self.size == index:
            cur = ListNode(val)
            cur.prev = self.tail
            self.tail.next = cur
            self.tail = cur
            self.size += 1
        else:
            cur = self.head
            for i in range(index-1):
                cur = cur.next
            temp = ListNode(val)
            temp.prev = cur
            temp.next = cur.next
            cur.next = temp
            self.size += 1


    def deleteAtIndex(self, index: int) -> None:
        if self.size <= index:
            return None
        cur = self.head
        for i in range(index-2):
            cur = cur.next
        if cur.next == self.tail:
            self.tail = cur
            cur.next = None
        else:
            cur.next.next.prev = cur
            cur.next = cur.next.next
        self.size -= 1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)