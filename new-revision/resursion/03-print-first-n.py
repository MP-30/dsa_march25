'''
print first n natural numbers.
'''

def solve(n):

    if n == 1:
        print(1,end=" ")
        return
    solve(n-1)
    print(n, end=" ")



def solve1(n):

    if n <= 0:
        return
    solve(n-1)
    print(n, end=" ")

solve(5)
print()
solve1(5)
