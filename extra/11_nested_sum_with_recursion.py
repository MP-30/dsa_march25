'''
recursively sum numeric leaves. For each list, sum its inner contents and add the subtotal.
'''

def solve(arr):
    result =0
    for item in arr:
        if isinstance(item,list):
            result += solve(item)
        else:
            result += item
    return result

def solve1(arr):
    result = 0
    for item in arr:
        if isinstance(item,list):
            result += solve1(item)
        else:
            result += item
    return result


print(solve([1, [2, [3, 4]], 5]))
# print(solve([1, [2, [3, 4]], 5]) == 15)
