'''
sum of n natural numbers using recursion
'''
def solve(n):

    if n == 1:
        return 1
    return n + solve(n-1)


print(solve(7))