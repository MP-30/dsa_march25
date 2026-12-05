'''
find factorial given n
'''

def solve(a):
    if a < 0:
        raise ValueError("Factorial not possible for this value")
    else:
        if a == 0 :
            return  1
        return solve(a-1) * a

print(solve(5))