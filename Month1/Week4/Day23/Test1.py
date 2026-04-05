# Logic:Palindrome
# Normalize string (lowercase, remove non-alphanumerics)
# Compare with its reverse
class palind:
    def __init__(self, string):
        self.string = string

    def Palin(self):
        s = self.string.replace(" ","")
        s = "".join(c for c in s if c.isalnum())
        s = s.lower()
        t = s[::-1]
        if s == t:
            return True
        else:
            return False

p = palind("Madam")
if p.Palin():
    print("String is a palindrome")
else:
    print("Non palindrome")
a = palind("A man a plan a canal Panama")
a.Palin()
if a.Palin():
    print("String is a palindrome")
else:
    print("Non palindrome")

