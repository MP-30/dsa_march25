def solve(A):
    def helper(n):
        if n == 0:
            return
        print(n, end=" ")
        helper(n-1)
        print(n, end=" ")
    helper(A)
    print()

solve(4)