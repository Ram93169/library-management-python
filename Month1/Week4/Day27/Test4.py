# Count strings starting with vowel
# Input: ["apple", "banana", "orange", "grape"]
# Output: 2
count=0
word = ["apple", "banana", "orange", "grape"]
for i in word:
    if i[0] in "aeiou":
        count+=1
print(count)