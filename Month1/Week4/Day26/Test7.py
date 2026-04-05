# Search a value
# Search for value 30
# Print Found or Not Found
# Use traversal logic only
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def search_value(self, value):
        current = self

        while current:
            if current.data == value:
                print("Found")
                return
            current = current.next

        print("Not Found")



n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4

n1.search_value(30)


