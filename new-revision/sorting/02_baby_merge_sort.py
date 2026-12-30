'''
Give A[n] and B[n]. Both are sorted. Make an array C[n+m],
which is sorted and contains all elements from A and B.
'''
A = [-1,2,6]
B = [3,4,5]
C = [-1,2,3,4,5,6]

def solve(a,b):
    result = []
    i=j=0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i +=1
        else:
            result.append(b[j])
            j +=1
    while i < len(a):
        result.append(a[i])
        i +=1
    while j < len(b):
        result.append(b[j])
        j +=1
    return result

print(solve(A,B))
