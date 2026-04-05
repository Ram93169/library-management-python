# Stack using Python list
# Concept: Stack = LIFO (Last In, First Out)
# Operations (using list):
# push → append()
# pop → pop()
# peek → stack[-1]
# is_empty → len(stack) == 0
stack = []
stack.append(10) # push
stack.append(20) #push
print(stack)
top = stack[-1] # peek
print(top)
stack.pop()
print(stack)