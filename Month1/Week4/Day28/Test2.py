# Write Python code to reverse a string using stack logic (use list as stack).
class revers:
    def __init__(self, word):
        self.word = word

    def reverse_word(self):
        stack=[]
        revers_word = ""
        for ch in self.word:
            stack.append(ch)

        for i in range(len(stack)):
            revers_word+=stack.pop()
        print(revers_word)
r = revers("Ram")
r.reverse_word()
