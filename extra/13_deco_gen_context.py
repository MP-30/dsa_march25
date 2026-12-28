def count_upto(n):
    current = 1
    while current<= n:
        yield current
        current +=1

gen = count_upto(5)
# print(next(gen))
# print(next(gen))

# for num in gen:
#     print (num)

import time

def timer(func):
    def wrapper(*args, **kwargs):
        a = time.time()
        result  = func(*args, **kwargs)
        b = time.time()
        exe_time = abs(a-b)
        print(exe_time)
        return result

    return wrapper

@timer
def slow_sum(n:int):
    return sum(range(n))

# print(slow_sum(5))

import copy
original = [[1,2],[3,7]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)
original[1][0] = 9
print(shallow)
print(deep)

def solve(s):
    left = 0
    longest = 0
    seen = set()
    for right in range(0,len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left +=1
        seen.add(s[right])
        longest = max(longest, right - left +1)
    return longest