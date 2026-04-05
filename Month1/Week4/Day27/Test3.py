# Reverse each string in array
# Input: ["abc", "def", "ghi"]
# Output: ["cba", "fed", "ihg"]
word = ["abc", "def", "ghi"]
out_word = []
for i in word:
    out_word.append(i[::-1])
print(out_word)