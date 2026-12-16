def solve(A,B):
    freq = {}
    for i in range(B):
        freq[A[i]] = freq.get(A[i],0) +1
    right = B
    result = [len(freq)]
    while right < len(A):
        incoming = A[right]
        freq[incoming] = freq.get(incoming,0) +1

        outgoing = A[right -B]
        freq[outgoing] -=1
        if freq[outgoing] ==0:
            del freq[outgoing]
        right +=1
        result.append(len(freq))
    return result

A = [1,2,1,3,4,3]
B = 3
print(solve(A,B))