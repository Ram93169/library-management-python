word = ["abc", "a1b", "xyz"]
res = False
for i in word:
    for ch in i:
        if ch.isdigit():
            res = True
            break
print(res)