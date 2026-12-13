def solve(a):
    i = 0
    def helper(i):
        if i >= len(a)//2:
            return 1
        if a[i] != a[len(a)-1-i]:
            return 0
        return helper(i +1)

    return (helper(0))


a = "strings"
print(solve(a))