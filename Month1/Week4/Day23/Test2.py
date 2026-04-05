# Anagram
# Normalize both strings
# Compare sorted characters or character counts
# "listen", "silent" → True
# "hello", "world" → False
class Anagram:
    def __init__(self, string1, string2):
        self.string1 = string1
        self.string2 = string2

    def is_anagram(self):
        s1 = self.string1.lower()
        s2 = self.string2.lower()
        s1 = "".join(c for c in s1 if c.isalnum())
        s2 = "".join(c for c in s2 if c.isalnum())
        s1 = "".join(sorted(s1))
        s2 = "".join(sorted(s2))
        if s1 == s2:
            return  True
        else:
            return False

a = Anagram("Triangle","Integral")
if a.is_anagram():
    print("Both strings are anagram")
else:
    print("Its not a anagram")

a = Anagram("hello","worlD")
if a.is_anagram():
    print("Both strings are anagram")
else:
    print("Its not a anagram")