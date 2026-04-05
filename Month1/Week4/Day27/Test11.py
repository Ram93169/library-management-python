# Remove strings with length < 4
# Input: ["hi", "hello", "hey", "python"]
# Output: ["hello", "python"]
word = ["hi", "hello", "hey", "python"]
result = []
for i in word:
    if len(i) >= 4:
        result.append(i)
print(result)