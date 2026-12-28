'''
Traverse each list recursively. Append scalar value in their original order. A shared output list avoids
repeatedly copying intermediate lists.
'''
def flatten(items):
    result = []
    def helper(value):
        for i in value:
            if isinstance(i,list):
                helper(i)
            else:
                result.append(i)
    helper(items)
    return result

def solve(items):
    result = []
    def helper(value):
        for i in value:
            if isinstance(i,list):
                helper(i)
            else:
                result.append(i)
    helper(items)
    return result

a = [1, [2, [3, 4]], 5]
b = [[], [1], []]
print(flatten(a))
print(flatten(b))
# assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
# assert flatten([[], [1], []]) == [1]