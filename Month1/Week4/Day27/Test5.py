# Find palindrome strings
# Input: ["madam", "hello", "level", "world"]
# Output: ["madam", "level"]
word = ["madam", "hello", "level", "world"]
result = []
for i in word:
    if i == i[::-1]:
        result.append(i)
print(result)