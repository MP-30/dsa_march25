'''
Given a,n. Return a^n.
'''
def solve(a,n):
    if n == 0:
        return 1.0
    if n < 0:
        return 1.0/ solve(a, -n)
    half = solve(a, n//2)
    if n % 2 == 0:
        return half * half
    return half * half * a
    ...

print(solve(2.00,-2))