def solve(a):
    def find_sum(a):
        if a < 10:
            return a
        return a % 10 + find_sum(a//10)
    if a < 10 :
        return 1 if a == 1 else 0
    else:
        return solve(find_sum(a))


a = 835571
print(solve(a))