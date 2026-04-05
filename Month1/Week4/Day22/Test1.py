# Count even numbers
# One loop?
# Nested?
# ➡ What is Big-O?

arr = [1,2,3,4,5,6,7,8,9,10]
count = 0
for i in range(len(arr)):
    if arr[i] % 2 == 0:
        count+=1
print(count)

# BIG-O: O(n)