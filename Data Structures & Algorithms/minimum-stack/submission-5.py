class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class MinStack:    
    def __init__(self):
        self.root = None
        self.tail = None
        self.min = []

    def push(self, val: int) -> None:
        new_node = Node(val)

        if not self.tail:
            self.root = new_node
            self.tail = new_node
            self.min.append(new_node)
            return

        new_node.left = self.tail
        if self.tail is not None:
            self.tail.right = new_node
        self.tail = new_node

        if val <= self.min[-1].data:
            self.min.append(new_node)

    def pop(self) -> None:
        if not self.tail:
            return

        if self.tail.data == self.getMin() and  self.min:
            self.min.pop()

        if not self.tail.left:
            self.root = None

        self.tail = self.tail.left


    def top(self) -> int:
        if not self.tail:
            return 0

        return self.tail.data

    def getMin(self) -> int:
        if not self.min:
            return 0

        return self.min[-1].data
        
