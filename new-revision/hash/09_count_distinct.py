def solve(A):
    freq = {}
    for i in A:
        freq[i] = freq.get(i,0) +1
    return (len(freq))


A = [3,3,3,9,0,1,0]
print(solve(A))