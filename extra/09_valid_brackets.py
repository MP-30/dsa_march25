'''
Stack tracks opening brackets. On closing bracket check it matches last opening. O(n) time and O(n) worst-case space.
'''
def solve(s):
    stack = []
    bracket_map = {")":"(", "}":"{", "]":"["}
    for char in s:
        if char in bracket_map:
            top_element = stack.pop() if stack else '#'
            if top_element != bracket_map[char]:
                return False
        else:
            stack.append(char)
    return not stack


print(solve("({[]})"))
# assert valid_brackets("({[]})")
# assert not valid_brackets("([)]")
# assert valid_brackets("")