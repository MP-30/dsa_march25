A = [8, 9, 5, 6, 5, 5]
B = 5
def allIndices(A,B):
    result = []
    def helper(idx):
        if idx == len(A):
            return
        if A[idx] == B:
            result.append(idx)
        return helper(idx +1)
    helper(0)
    return result
    ...

print(allIndices(A,B))