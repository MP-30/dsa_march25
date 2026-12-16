def solve(A,B):
    freq = dict()
    result = []
    for i in A:
        freq[i] = freq.get(i,0) +1
    for j in B:
        if j in freq:
            result.append(freq[j])
        else:
            result.append(0)
    print(freq)
    print(result)


A = [2,5,9,2,8]
B = [3,2]
print(solve(A,B))