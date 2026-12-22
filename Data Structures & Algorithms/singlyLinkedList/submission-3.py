class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class LinkedList:

    def __init__(self):
        self.head = None
        self.size = 0
        self.tail = self.head
    
    def get(self, index: int) -> int:
        cur = self.head
        if index < 0 or index >= self.size:
            return -1
        else:
            for i in range(index):
                cur = cur.next
            return cur.val
        
    def insertHead(self, val: int) -> None:
        cur = Node(val)
        cur.next = self.head
        self.head = cur    
        self.size += 1
        if self.size == 1:
            self.tail = cur

    def insertTail(self, val: int) -> None:
        if not self.head:
            cur = Node(val)
            self.head = cur
            self.tail = cur
            self.size += 1
        else:
            cur = self.tail
            cur.next = Node(val)
            self.size += 1
            self.tail = cur.next

    def remove(self, index: int) -> bool:
        cur = self.head
        if index < 0 or index >= self.size:
            return False
        elif index == 0:
            self.head = self.head.next
            if self.size == 0:
                self.tail = self.head
        else:
            prev = None
            for i in range(index):
                prev = cur
                cur = cur.next    
            if self.tail == prev.next:
                self.tail = prev
            prev.next = prev.next.next
        self.size -= 1
        return True
        

    def getValues(self) -> List[int]:
        cur = self.head
        lst = []
        while cur:
            lst.append(cur.val)
            cur = cur.next
        return lst
