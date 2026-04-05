# In a singly linked list, how do you traverse the list?
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def travers(self):
        current =self

        while current:
            print(current.data)
            current = current.next