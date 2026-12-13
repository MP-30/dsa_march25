def FirstIndex(a,b):
    def find_num(i):
        if i == len(a):
            return -1
        if a[i] == b:
            return i
        return find_num(i +1)
    return find_num(0)

a = [-3,5,6,2]
b = 6
print(FirstIndex(a,b))