# Move to Practice 6: Find last node value
# Task (traversal only):
# Traverse till the end
# Print only the last node’s data
# # Print in single line
# Using the same list 10 → 25 → 30 → 40
# Task
# Traverse the list
# Print output in one line
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def travers(self):
        current = self
        while current:
            if not current.next:
                print(current.data)
            current = current.next

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4

n1.travers()