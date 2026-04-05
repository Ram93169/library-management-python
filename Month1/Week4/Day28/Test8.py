# Write code to check if any number in a list is even.
# Input: [1, 3, 5, 8] → Output: True
num = [1, 3, 5, 8]
for i in num:
    if i%2 == 0:
        print("Yes it has even")
        break
