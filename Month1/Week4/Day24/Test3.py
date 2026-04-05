# Implement a Stack class with:
# push
# pop
# peek
# is_empty
class Stack:
    def __init__(self, num):
        self.num = num
        self.st = []

    def stack_operation(self):
        self.st.append(self.num)
        self.st.append(self.num+10)
        print(self.st)
        self.st.pop()
        print(self.st)
        t = self.st[-1]
        print(t)
        if len(self.st) == 0:
            print(True)
        else:
            print(False)


s = Stack(10)
s.stack_operation()
