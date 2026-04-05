# Count vowels in each string
# Input: ["apple", "sky", "education"]
# Output: [2, 0, 5]
input = ["apple", "sky", "education"]
output = []

for i in input:
    count = 0
    for ch in i.lower():
        if ch in "aeiou":
            count+=1
    output.append(count)

print(output)