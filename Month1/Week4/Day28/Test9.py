# Reverse a list using stack logic.
list = [1,2,3,4,5]
reverse_list=[]
for i in range(len(list)):

    reverse_list.append(list.pop())
print(reverse_list)