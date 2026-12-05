def solve(A):
    def helper(n):
        if n <= 0:
            return
        print(n,end=" ")
        helper(n-1)

    helper(A)
    print()

solve(10)