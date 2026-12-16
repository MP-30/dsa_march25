def solve(A):
    summ = 0
    freq = {0:1}
    result = 0
    for i in A:
        summ += i
        if freq.get(summ,0) != 0:
            result += freq[summ]
        freq[summ] = freq.get(summ,0) +1

    return result


A = [1,-1,-2,2]
a = [6,-1,-3,4,-2,2,4,6,-12,-7]
print(solve(a))
[0, 6, 5, 2, 6, 4, 6, 10, 16, 4, -3]

