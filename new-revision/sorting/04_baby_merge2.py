'''
Given n array elements and 3 indices s,m,e (s < m < e)
You need to sort subarray [s,e]
Note:
    1. Subarray [s,m] is sorted.
    2. Subarray [m+1,e] is sorted.
'''
a = [4,8,10,11,12,5,6,7,2,1]
s = 2
m = 4
e = 7
def solve(a,s,m,e):
    i = s
    j = m +1
    temp = []
    while i <= m and j <= e:
        if a[i] <= a[j]:
            temp.append(a[i])
            i +=1
        else:
            temp.append(a[j])
            j +=1
    while i <=m:
        temp.append(a[i])
        i +=1
    while j <=e:
        temp.append(a[j])
        j +=1
    a[s:e+1] = temp
    return a


print(solve(a, s, m, e))