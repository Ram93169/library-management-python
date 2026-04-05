# Parentheses validation
# Problem: Check if a string has valid brackets: () { } [ ]
# Rule: # Opening bracket → push to stack
# Closing bracket → stack must not be empty and must match top
# At end → stack must be empty
def is_valid(s):
    stack = []
    pairs = {')':'(', '}':'{', ']':'['}

    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(is_valid("({})"))
print(is_valid("[}{]"))