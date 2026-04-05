# Traverse the list
# Count how many nodes are present
# Print the count


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


    def traversal(self):
        current = self
        count=0

        while current:
            count+=1
            current = current.next
        print(count)


n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4

n1.traversal()


