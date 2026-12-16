def solve(A,B):
    freq = {}
    result = []
    for i in A:
        freq[i] = freq.get(i,0) +1
    for j in B:
        if freq.get(j,0) >0:
            result.append(j)
            freq[j] -=1

    return(result)

A = [1,2,2,1]
B = [2,3,1,2]
print(solve(A,B))