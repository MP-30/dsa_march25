'''
print first n natural numbers.
'''

def solve(n):
    if n <= 0:
        return
    solve(n-1)
    print(n, end=" ")

solve(5)