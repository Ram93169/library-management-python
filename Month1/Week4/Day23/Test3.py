# Reverse Words
# Reverse each word or reverse word order (clarify requirement).
# Logic: Split → reverse list → join
# "Hello World"
# "Python is easy"
class reverse:
    def __init__(self, string):
        self.string = string

    def reverse_words(self):
        words = self.string
        words = words.split()
        words = words[::-1]
        words = " ".join(words)
        print("'",words,"' is reverse of", self.string)

r = reverse("Hello World")
r.reverse_words()

