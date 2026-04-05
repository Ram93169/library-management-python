# Reverse a string (stack)
# Input: "python"
# Output: "nohtyp"

class stack:
    def __init__(self):
        self.st = []

    def push(self, string):
        for ch in string:
            self.st.append(ch)

    def pop(self):
        rev = []
        while self.st:
            rev.append(self.st.pop())
        return "".join(rev)

s = stack()
s.push("python")
print(s.pop())