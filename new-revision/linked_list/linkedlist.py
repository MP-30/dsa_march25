class Node:
    def __init__(self, val: int):
        self.val = val
        self.next : Node | None = None

class LinkedList:
    def __init__(self):
        self.head: Node | None = None

    def prepend(self, val: int):
        ...