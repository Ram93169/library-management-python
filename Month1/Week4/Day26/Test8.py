# # Create & Traverse 10 → 20 → 30 → 40
# Create nodes
# Link them
# Traverse and print values
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def traversal(self):
        current = self

        while current:
            print(current.data)
            current = current.next


n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4

n1.traversal()
n2.data = 25
n1.traversal()