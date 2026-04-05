# Count consonants in each string
# Input: ["apple", "sky", "why"]
# Output: [3, 3, 3]

word = ["apple", "sky", "why"]
result = []
for i in word:
    j=0
    for ch in i.lower():
        if ch not in "aeiou" and ch.isalpha():
            j+=1
    result.append(j)
print(result)
