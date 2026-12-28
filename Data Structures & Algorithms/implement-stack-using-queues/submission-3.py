class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyStack:

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0
        

    def push(self, x: int) -> None:
        if self.front == None:
            self.front = Node(x)
            self.rear = self.front
            self.size = 1
        else:
            self.rear.next = Node(x)
            self.rear = self.rear.next
            self.size += 1
        # print('push',self.rear.val)

    def pop(self) -> int:
        if self.size == 1:
            val = self.front.val
            self.front = None
            self.rear = None
            self.size = 0
            return val
        temp = self.front
        for i in range(self.size-2):
            temp = temp.next
        
        temp2 = temp.next
        self.rear = temp
        self.size -= 1
        if self.size == 0:
            self.front = None
        # print('pop', temp.val)
        # print('size', self.size)
        return temp2.val
        

    def top(self) -> int:
        # print('top', self.rear.val)
        return self.rear.val
        

    def empty(self) -> bool:
        if self.size == 0:
            return True
        return False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()