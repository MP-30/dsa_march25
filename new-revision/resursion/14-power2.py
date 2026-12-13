def solve(a,b):



    if b == 1:
        return a
    half = solve(a, b // 2)
    if b % 2 == 0:
        return half * half
    else:
        return half * half * a



print(solve(2,10))