def solve1(a,b):
    largest = 1
    minimum = min(a,b)
    maxx = max(a,b)
    for i in range(1,minimum+1):
        if minimum % i == 0:
            if maxx % i ==0:
                largest = i
    print(largest)


def solve(a,b):
    ...

a = 10
b = 15
print(solve1(a,b))