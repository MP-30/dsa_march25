def solve(A):
    freq = {}
    result = 0
    for i in A:
        freq[i] = freq.get(i,0) +1
    for l,k in freq.items():
        if k == 1:
            result +=1
    return result

A = [3,3,3,9,0,1,0]
print(solve(A))