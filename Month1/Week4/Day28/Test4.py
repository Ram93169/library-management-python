# Write a function to check whether a given string is a palindrome.
class palind:
    def __init__(self, word):
        self.word = word

    def palindrome(self):
        return self.word == self.word[::-1]

p = palind("LEVEL")
print(p.palindrome())