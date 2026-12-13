def getMax(a):
    result = float('-inf')
    def find_max(i):
        nonlocal result
        if i == len(a):
            return
        result = max(result,a[i])
        find_max(i +1)

    find_max(0)
    return result

a = [12, 10,3,4,5]
print(getMax(a))