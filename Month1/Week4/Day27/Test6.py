# Join array strings and remove duplicates
# Input: ["ab", "bc", "cd"]
# Output: "abcd"
word = ["ab", "bc", "cd"]
i = "".join(word)
result = ""
for ch in i:
    if ch not in result:
        result+=ch
print(result)