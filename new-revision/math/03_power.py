def solve(a,b,c):
    if a == 0:
        return 0
    a %=c
    def helper(i):
        if i == 0:
            return 1 % c
        half = helper(i // 2)
        res = (half * half) % c
        if i % 2 ==1:
            res = (res * a) %c
        return res
    return helper(b)

a = 3
b = 3
c = 1
print(solve(a,b,c))