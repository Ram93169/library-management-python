# Create a simple Linked List manually
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

n1.next = n2
n2.next = n3

# n1 is the head of linked list

print(n1.data, n1.next.data)