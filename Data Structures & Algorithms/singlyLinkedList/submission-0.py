class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class LinkedList:

    def __init__(self):
        self.head = None
        self.size = 0
    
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

    def insertTail(self, val: int) -> None:
        if not self.head:
            self.head = Node(val)
            self.size += 1
        else:
            cur = self.head
            prev = None
            for i in range(self.size):
                prev = cur
                cur = cur.next
            prev.next = Node(val)
            self.size += 1

    def remove(self, index: int) -> bool:
        cur = self.head
        if index < 0 or index >= self.size:
            return False
        elif index == 0:
            self.head = self.head.next
        else:
            prev = None
            for i in range(index):
                prev = cur
                cur = cur.next    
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
