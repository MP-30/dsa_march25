'''
find factorial given n
'''

def solve(a):
    if a == 1 :
        return  1
    return solve(a-1) * a

print(solve(5))