def solve(a):
    maxx = -1
    count = 0
    for i in range(0,len(a)):
        maxx = max(a[i], maxx)
        if maxx == i:
            count +=1
    return count

# TODO
a = [2,0,1,3]
print(solve(a))