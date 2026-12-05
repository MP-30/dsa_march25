'''
print n natural numbers in reverse order
'''
def solve(n):
    if n == 0:
        return
    print(n, end=" ")
    solve(n-1)


solve(5)