def solve(arr):
    freq = {}

    a = 0
    for i in arr:
        freq[i] = freq.get(i,0) +1
    for j in range(0,3):
        if freq.get(j,0) != 0:
            for k in range(1,freq[j]+1):
                arr[a] = j
                a +=1

    return arr


A = [0, 1, 2, 0, 1, 2]
print(solve(A))