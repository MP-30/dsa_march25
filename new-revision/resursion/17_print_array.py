a = [6,-2,5,3]
def solve(a):
    i = 0
    def helper(a,i):
        if i == len(a):
            return
        print(a[i], end=" ")
        helper(a,i+1)
    helper(a,i)
    print()
solve(a)