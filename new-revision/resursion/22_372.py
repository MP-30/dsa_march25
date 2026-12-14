def solve(a,b):
    c = 0
    for i in range(len(b)):
        c += (b[i] * (10 ** (len(b)-i-1)))


    def helper(i):
        if i == 0:
            return 1
        return a * helper(i-1)
    half = helper(c//2)
    if c % 2 == 0:
        return (half * half)
    else:
        return (half * half * a)

a = 2
b = [1,3,4]
# a = 1
# b = [4, 3, 3, 8, 5, 2]
print(solve(a,b))