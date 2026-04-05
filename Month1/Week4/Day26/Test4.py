# Create a linked list: 5 → 15 → 25
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def travers(self):
        current = self

        while current:
            print(current.data)
            current = current.next

n1 = Node(5)
n2 = Node(15)
n3 = Node(25)

n1.next = n2
n2.next = n3

n1.travers()
n2.data = 50
n1.travers()