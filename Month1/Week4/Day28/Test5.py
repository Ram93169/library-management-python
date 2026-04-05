# Write Python code to find the maximum element in a list without using max().
list = [3,4,5,1,4,7]
max=list[0]
for i in range(len(list)):
    if list[i] > max:
        max = list[i]
print(max)
