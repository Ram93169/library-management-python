# Find shortest string in array
# Input: ["python", "is", "easy", "to"]
# Output: "is"
word = ["python", "is", "easy", "to"]
a = word[0]
word_len = len(a)

for i in word:
    if len(i) < word_len:
        word_len = len(i)
        a = i

print(a)
