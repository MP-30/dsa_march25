'''
print first n natural numbers.
'''

def solve(n):

    if n == 1:
        print(1,end=" ")
        return
    solve(n-1)
    print(n, end=" ")

solve(5)