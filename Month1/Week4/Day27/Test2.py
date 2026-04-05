# Find longest string in array
# Input: ["python", "is", "easy", "language"]
# Output: "language"
word = ["python", "is", "easy", "language"]
word_len = 0
for i in word:
    if len(i) > word_len:
        word_len = len(i)
        a = i
print(a)